#!/usr/bin/env python3
"""Deterministic Agent Baseline (agentbaseline.org) auditor for local AI agent harnesses and agent repos."""

from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

RULE_BYTE_CAP = 24_000
ALWAYS_ON_TOKEN_CAP = 20_000
MUTATING_TOOLS = {"write_file", "write_to_file", "edit_file", "replace_file_content", "notebook_edit"}
TOOL_ALIAS_PAIRS = [
    ({"read_file", "view_file"}, "read_file/view_file"),
    ({"edit_file", "replace_file_content"}, "edit_file/replace_file_content"),
    ({"write_file", "write_to_file"}, "write_file/write_to_file"),
]
SECRET_RE = re.compile(
    r'("private_key"\s*:\s*"-----BEGIN\s+PRIVATE\s+KEY-----|AIzaSy[0-9A-Za-z_-]{33})'
)


def _parse_yaml_frontmatter(text: str) -> dict[str, Any]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    block = parts[1]
    if yaml is not None:
        try:
            loaded = yaml.safe_load(block)
        except yaml.YAMLError:
            return {}
        return loaded if isinstance(loaded, dict) else {}
    # Lightweight fallback when PyYAML is absent in a project venv
    out: dict[str, Any] = {}
    current_list_key: str | None = None
    for line in block.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.lstrip().startswith("- ") and current_list_key:
            out.setdefault(current_list_key, []).append(line.lstrip()[2:].strip().strip('"\''))
            continue
        current_list_key = None
        if ":" in line:
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip().strip('"\'')
            if v == "":
                current_list_key = k
                out[k] = []
            elif v.lower() in ("true", "false"):
                out[k] = v.lower() == "true"
            elif v == "[]":
                out[k] = []
            else:
                out[k] = v
    return out


def _load_controls_catalog(controls_path: Path) -> list[dict[str, Any]]:
    raw = controls_path.read_text(encoding="utf-8")
    if yaml is not None:
        for doc in yaml.safe_load_all(raw):
            if isinstance(doc, dict) and "controls" in doc:
                return list(doc["controls"])
    # Fallback count/id extraction
    ids = re.findall(r"^\s*-\s*id:\s*([A-Z]{3}-\d{2})\b", raw, flags=re.M)
    return [{"id": cid, "outcome": cid.split("-")[0]} for cid in ids]


def _unicode_bar(passed: int, total: int, width: int = 16) -> str:
    if total <= 0:
        return "░" * width
    filled = round((passed / total) * width)
    return ("█" * filled) + ("░" * (width - filled))


def audit_harness(config_dir: Path, external_dir: Path) -> dict[str, Any]:
    """Audits a Level-1 local AI coding agent customization harness against 6 Agent Baseline checks."""
    bundled_controls = Path(__file__).resolve().parent.parent / "assets" / "controls.yaml"
    ext_controls = external_dir / "agentbaseline" / "controls.yaml"
    controls_file = ext_controls if ext_controls.is_file() else bundled_controls
    catalog = _load_controls_catalog(controls_file) if controls_file.is_file() else []

    violations: list[dict[str, str]] = []
    checks: list[dict[str, Any]] = []

    # 1. DIS-01 / DIS-04: Authoritative Agent & Component Registry (zero broken symlinks or malformed skills/agents)
    skills_dir = config_dir / "skills"
    agents_dir = config_dir / "agents"
    rules_dir = config_dir / "rules"

    broken_links: list[str] = []
    skill_count = 0
    archived_skill_count = 0
    if skills_dir.is_dir():
        for entry in sorted(os.listdir(skills_dir)):
            p = skills_dir / entry
            if os.path.islink(p) and not p.exists():
                broken_links.append(str(p))
                continue
            if p.is_dir():
                md = p / "SKILL.md"
                if md.is_file():
                    skill_count += 1
                    fm = _parse_yaml_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
                    if not fm.get("name") or not fm.get("description"):
                        broken_links.append(f"{md} (missing name/description)")
                elif (p / "SKILL.md.archived").is_file():
                    archived_skill_count += 1
                else:
                    broken_links.append(f"{p} (missing SKILL.md)")

    dis_ok = len(broken_links) == 0 and len(catalog) == 35
    if not dis_ok:
        detail = f"Broken/malformed entries: {broken_links}" if broken_links else f"Expected 35 controls in {controls_file}, got {len(catalog)}"
        violations.append({"control": "DIS-04", "detail": detail})
    checks.append({"control": "DIS-04", "title": "Component & schema registry integrity", "passed": dis_ok})

    # 2. CON-01: Rule byte & standing token admission caps
    always_on_bytes = 0
    oversize_rules: list[str] = []
    has_authority_guardrail = False
    if rules_dir.is_dir():
        for rf in sorted(rules_dir.glob("*.md")):
            txt = rf.read_text(encoding="utf-8", errors="replace")
            b_len = len(txt.encode("utf-8"))
            if b_len >= RULE_BYTE_CAP:
                oversize_rules.append(f"{rf.name} ({b_len}B)")
            fm = _parse_yaml_frontmatter(txt)
            trig = str(fm.get("trigger", "always_on")).lower()
            if trig == "always_on":
                always_on_bytes += b_len
                if "read-only" in txt.lower() and "git push" in txt.lower():
                    has_authority_guardrail = True

    est_tokens = always_on_bytes // 4
    con01_ok = len(oversize_rules) == 0 and est_tokens < ALWAYS_ON_TOKEN_CAP
    if not con01_ok:
        violations.append({"control": "CON-01", "detail": f"Rule cap exceeded: oversize={oversize_rules}, est_tokens={est_tokens}"})
    checks.append({"control": "CON-01", "title": "Standing rule byte & token admission budget", "passed": con01_ok})

    # 3 & 4. CON-02 (Lethal Trifecta) & CON-04 (Isolated Subagent Profiles)
    trifecta_agents: list[str] = []
    unisolated_agents: list[str] = []
    subagent_count = 0
    if agents_dir.is_dir():
        for af in sorted(agents_dir.glob("*.md")):
            fm = _parse_yaml_frontmatter(af.read_text(encoding="utf-8", errors="replace"))
            if fm.get("subagent") is True and fm.get("mainAgent") is False:
                subagent_count += 1
                inh_cust = fm.get("inheritCustomizations", True)
                inh_mcp = fm.get("inheritMcp", True)
                if inh_cust is not False or inh_mcp is not False:
                    unisolated_agents.append(af.name)
                tools = set(fm.get("tools") or [])
                for pair, label in TOOL_ALIAS_PAIRS:
                    if pair.issubset(tools):
                        unisolated_agents.append(f"{af.name} (duplicate tool alias: {label})")
                exec_pol = str(fm.get("commandExecutionPolicy", "auto")).lower()
                if (tools & MUTATING_TOOLS) and (inh_mcp is not False) and exec_pol == "eager":
                    trifecta_agents.append(af.name)

    con02_ok = len(trifecta_agents) == 0
    if not con02_ok:
        violations.append({"control": "CON-02", "detail": f"Lethal-trifecta subagents (write + ambient MCP + eager shell): {trifecta_agents}"})
    checks.append({"control": "CON-02", "title": "Zero lethal-trifecta subagent combinations", "passed": con02_ok})

    con04_ok = len(unisolated_agents) == 0
    if not con04_ok:
        violations.append({"control": "CON-04", "detail": f"Subagent profile violations: {unisolated_agents}"})
    checks.append({"control": "CON-04", "title": "Isolated subagent capability profiles", "passed": con04_ok})

    # 5. AUT-02 / AUT-05: Authority & explicit push/submit approval guardrail
    if not has_authority_guardrail:
        violations.append({"control": "AUT-05", "detail": "No always_on rule enforcing read-only default & explicit git push approval"})
    checks.append({"control": "AUT-05", "title": "Read-only default & independent push approval rule", "passed": has_authority_guardrail})

    # 6. RES-05: Supply-chain & rug-pull SHA-256 verification on external-skills-lock.json (fail-closed)
    lock_file = external_dir / "external-skills-lock.json"
    tampered: list[str] = []
    verified_files = 0
    if not lock_file.is_file():
        tampered.append("Missing external-skills-lock.json")
    else:
        try:
            lock = json.loads(lock_file.read_text(encoding="utf-8"))
            if not isinstance(lock, dict):
                tampered.append("Malformed external-skills-lock.json (expected object)")
                lock = {}
        except (OSError, json.JSONDecodeError) as exc:
            tampered.append(f"Corrupt external-skills-lock.json ({exc})")
            lock = {}
        for sk, meta in (lock.get("skills") or {}).items():
            for rel, exp_sha in (meta.get("files_sha256") or {}).items():
                verified_files += 1
                fp = external_dir / "skills" / sk / rel
                if not fp.is_file():
                    tampered.append(f"skills/{sk}/{rel} (missing)")
                elif hashlib.sha256(fp.read_bytes()).hexdigest() != exp_sha:
                    tampered.append(f"skills/{sk}/{rel} (SHA-256 mismatch)")
        for sc, meta in (lock.get("schemas") or {}).items():
            base_p = Path(meta["path"]) if meta.get("path") else (external_dir / sc)
            for rel, exp_sha in (meta.get("files_sha256") or {}).items():
                verified_files += 1
                fp = base_p / rel
                if not fp.is_file():
                    tampered.append(f"schemas/{sc}/{rel} (missing)")
                elif hashlib.sha256(fp.read_bytes()).hexdigest() != exp_sha:
                    tampered.append(f"schemas/{sc}/{rel} (SHA-256 mismatch)")
        if not tampered and verified_files == 0:
            tampered.append("Empty external-skills-lock.json (0 locked files)")

    res05_ok = len(tampered) == 0
    if not res05_ok:
        violations.append({"control": "RES-05", "detail": f"Rug-pull / lockfile drift detected: {tampered[:5]}"})
    checks.append({"control": "RES-05", "title": "SHA-256 rug-pull verification on locked 3P shelf", "passed": res05_ok})

    passed_count = sum(1 for c in checks if c["passed"])
    return {
        "target": "harness",
        "controls_catalog_count": len(catalog),
        "inventory": {
            "skills": skill_count,
            "archived_skills": archived_skill_count,
            "leaf_subagents": subagent_count,
            "always_on_rule_bytes": always_on_bytes,
            "estimated_always_on_tokens": est_tokens,
        },
        "passed": passed_count,
        "total": len(checks),
        "checks": checks,
        "violations": violations,
    }


def audit_repo(repo_path: Path) -> dict[str, Any]:
    """Audits an agent / ADK / MCP repository across the 6 Agent Baseline outcomes (12 concrete checks)."""
    repo_path = repo_path.resolve()
    skip_dirs = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", "results", "archive"}

    files: list[Path] = []
    for root, dirs, filenames in os.walk(repo_path):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for fn in filenames:
            p = Path(root) / fn
            if p.is_file():
                files.append(p)

    rel_names = {str(p.relative_to(repo_path)) for p in files}
    code_texts: list[tuple[str, str]] = []
    for p in files:
        if p.suffix in {".py", ".ts", ".js", ".go", ".rs", ".md", ".yaml", ".yml", ".json", ".toml", ".sh"} or p.name == "Dockerfile":
            try:
                if p.stat().st_size <= 512_000:
                    code_texts.append((str(p.relative_to(repo_path)), p.read_text(encoding="utf-8", errors="replace")))
            except OSError:
                continue

    joined = "\n".join(txt for _, txt in code_texts)

    def has_pattern(pat: str) -> bool:
        return re.search(pat, joined, flags=re.I) is not None

    secret_hits = [rel for rel, txt in code_texts if SECRET_RE.search(txt)]

    raw_checks = [
        # DIS
        ("DIS", "DIS-01", "Agent definitions inventoried in source", has_pattern(r"\b(LlmAgent|SequentialAgent|LoopAgent|BaseAgent|agent_registry)\b|\bAgent\(")),
        ("DIS", "DIS-04", "Tool / MCP / dependency manifest declared", any(n.endswith(("toolspec.json", "pyproject.toml", "package.json")) for n in rel_names)),
        # CON
        ("CON", "CON-01", "Dependency lockfile pinned (uv.lock / poetry.lock / package-lock)", any(n.endswith(("uv.lock", "poetry.lock", "package-lock.json", "pnpm-lock.yaml")) for n in rel_names)),
        ("CON", "CON-03", "Container or sandbox execution boundary present", any(Path(n).name == "Dockerfile" for n in rel_names) or has_pattern(r"\b(gVisor|SandboxClaim|TemporaryDirectory|mkdtemp)\b")),
        # AUT
        ("AUT", "AUT-01", "Explicit IAM / unauthenticated-deny / SPIFFE binding", has_pattern(r"(--no-allow-unauthenticated|spiffe|WorkloadIdentity|roles/run\.invoker|OIDC)")),
        ("AUT", "AUT-04", "Zero hardcoded API or service-account private keys in repo", len(secret_hits) == 0),
        # OBS
        ("OBS", "OBS-01", "Agent telemetry / OpenTelemetry / Cloud Logging wired", has_pattern(r"\b(opentelemetry|otel|OnlineEvaluator|cloud\.logging|trace_id|enable_tracing)\b")),
        ("OBS", "OBS-05", "Evaluation or run-outcome evidence persisted", has_pattern(r"\b(EvaluationSet|eval_results|dark_harness_runs|export_results)\b")),
        # VAL
        ("VAL", "VAL-01", "Adversarial agent/MCP security test scenarios present", has_pattern(r"\b(prompt_injection|indirect_injection|adversarial_scenarios|sandbox_escape|lethal_trifecta)\b")),
        ("VAL", "VAL-03", "Automated unit/artifact verification tests present", any(Path(n).name.startswith("test_") or Path(n).name.endswith(("_test.py", ".test.ts", ".test.js")) for n in rel_names)),
        # RES
        ("RES", "RES-01", "Bounded iteration / timeout circuit-breakers configured", has_pattern(r"\b(max_iterations|timeout\s*=|CancelExecution|SandboxClaim)\b")),
        ("RES", "RES-05", "Cryptographic skill or MCP toolspec SHA-256 lock present", any(n.endswith(("skills-lock.json", "toolspec-lock.json", "external-skills-lock.json")) for n in rel_names) or has_pattern(r"toolspec.*sha256|sha256.*toolspec")),
    ]

    outcomes_order = ["DIS", "CON", "AUT", "OBS", "VAL", "RES"]
    by_outcome: dict[str, dict[str, int]] = {o: {"passed": 0, "total": 0} for o in outcomes_order}
    gaps: list[dict[str, str]] = []
    check_rows: list[dict[str, Any]] = []

    for out_code, ctrl_id, desc, ok in raw_checks:
        by_outcome[out_code]["total"] += 1
        if ok:
            by_outcome[out_code]["passed"] += 1
        else:
            gaps.append({"outcome": out_code, "control": ctrl_id, "title": desc})
        check_rows.append({"outcome": out_code, "control": ctrl_id, "title": desc, "passed": ok})

    total_passed = sum(v["passed"] for v in by_outcome.values())
    total_checks = sum(v["total"] for v in by_outcome.values())

    return {
        "target": "repo",
        "repo_path": str(repo_path),
        "passed_checks": total_passed,
        "total_checks": total_checks,
        "outcomes": by_outcome,
        "checks": check_rows,
        "gaps": gaps,
    }


def format_harness_report(rep: dict[str, Any]) -> str:
    pct = round((rep["passed"] / rep["total"]) * 100, 1) if rep["total"] else 0.0
    bar = _unicode_bar(rep["passed"], rep["total"], 20)
    inv = rep["inventory"]
    lines = [
        f"Overall Baseline: [{bar}] {pct}%  ({rep['passed']} / {rep['total']})  | Catalog: {rep['controls_catalog_count']} controls",
        f"Inventory: {inv['skills']} skills · {inv['leaf_subagents']} isolated subagents · {inv['always_on_rule_bytes']}B (~{inv['estimated_always_on_tokens']} tok) always_on rules",
        "",
        "| Control | Check | Status |",
        "| :--- | :--- | :--- |",
    ]
    for c in rep["checks"]:
        lines.append(f"| `{c['control']}` | {c['title']} | {'PASS' if c['passed'] else 'FAIL'} |")
    if rep["violations"]:
        lines.append("\nViolations:")
        for v in rep["violations"]:
            lines.append(f"- `{v['control']}`: {v['detail']}")
    return "\n".join(lines)


def format_repo_report(rep: dict[str, Any]) -> str:
    pct = round((rep["passed_checks"] / rep["total_checks"]) * 100, 1) if rep["total_checks"] else 0.0
    bar = _unicode_bar(rep["passed_checks"], rep["total_checks"], 20)
    lines = [
        f"Overall Baseline: [{bar}] {pct}%  ({rep['passed_checks']} / {rep['total_checks']})  | Repo: {Path(rep['repo_path']).name}",
        "",
        "| Outcome | Progress | Score |",
        "| :--- | :--- | :--- |",
    ]
    rows = []
    for out_code, counts in rep["outcomes"].items():
        p, t = counts["passed"], counts["total"]
        o_pct = round((p / t) * 100) if t else 0
        rows.append((o_pct, out_code, p, t))
    rows.sort(key=lambda x: (-x[0], x[1]))
    for o_pct, out_code, p, t in rows:
        lines.append(f"| `{out_code}` | `[{_unicode_bar(p, t, 12)}] {o_pct}%` | {p} / {t} |")
    if rep["gaps"]:
        lines.append("\nOpen Control Gaps:")
        for g in rep["gaps"]:
            lines.append(f"- `{g['control']}` ({g['outcome']}): {g['title']}")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", choices=["harness", "repo"], default="harness")
    ap.add_argument("--path", type=str, default=".", help="Repository path when --target=repo")
    ap.add_argument("--config-dir", type=str, default="~/.agents", help="Local agent harness config directory")
    ap.add_argument("--external-dir", type=str, default="~/.agents/external", help="External locked skill/schema directory")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = ap.parse_args()

    cfg_dir = Path(args.config_dir).expanduser()
    ext_dir = Path(args.external_dir).expanduser()

    if args.target == "harness":
        res = audit_harness(cfg_dir, ext_dir)
        print(json.dumps(res, indent=2) if args.json else format_harness_report(res))
        sys.exit(0 if res["passed"] == res["total"] else 1)
    else:
        res = audit_repo(Path(args.path).expanduser())
        print(json.dumps(res, indent=2) if args.json else format_repo_report(res))
        sys.exit(0)


if __name__ == "__main__":
    main()
