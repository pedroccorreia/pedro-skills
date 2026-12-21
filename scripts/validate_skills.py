#!/usr/bin/env python3
"""Validate pedro-skills for Agent Skills spec conformance, relative links, and hygiene."""

from __future__ import annotations

import json
import pathlib
import re
import sys
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")

BLOCKED_SKILL_PATTERNS = (
    "gcalendar",
    "gmail",
    "gdrive",
    "gsheets",
    "gslides",
    "gdocs",
    "artifacts",
    "cloudtop-browser",
    "gcloud",
    "retro",
    "claude-design",
    "cxas-*",
    "google-agents-cli-*",
    "vertex-agent-*",
    "cloudrun-mcp-agent-registry",
)

LEAK_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("machine-local path", re.compile(r"/usr/local/google/|/google/src/|/google/bin/|~/\.gemini/|~/\.claude/|\bfile:///", re.I)),
    ("internal infra / corp term", re.compile(r"\bgoogle3\b|corp\.google\.com|\.corp\.goog\b|artifacts\.corp|googleplex|altostrat", re.I)),
    ("internal workflow / tool", re.compile(r"\b(?:citc|piper|buganizer|moma|sherpa|jetpack|jetski)\b|blaze-for-agents|cs --tool_tag", re.I)),
    ("internal review tool", re.compile(r"\bCritique\b")),
    ("internal shortlink", re.compile(r"(?<![\w/.-])go/[a-z][a-z0-9_-]{2,}|(?<![\w/.-])(?:b|cl)/\d{5,}")),
    ("personal LDAP", re.compile(r"\bpcorreia\b", re.I)),
    ("legacy fork naming", re.compile(r"claude-design|Claude Design|Claude\.ai", re.I)),
    (
        "host-specific tool name",
        re.compile(r"\b(run_command|invoke_subagent|call_mcp_tool|ask_question|moma_search|skill_search|WebSearch|mcp__claude-in-chrome|mcp__computer-use)\b"),
    ),
]

TEXT_SUFFIXES = {".md", ".py", ".sh", ".html", ".css", ".js", ".jsx", ".yaml", ".yml", ".json", ".toml", ".txt"}


def parse_frontmatter(text: str) -> dict[str, Any]:
    """Parse YAML frontmatter using PyYAML if installed, or a stdlib fallback."""
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    block = parts[1]
    if yaml is not None:
        loaded = yaml.safe_load(block)
        return loaded if isinstance(loaded, dict) else {}

    out: dict[str, Any] = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">", ">-", "|", "|-"):
                folded = []
                i += 1
                while i < len(lines) and (lines[i].startswith((" ", "\t")) or lines[i].strip() == ""):
                    folded.append(lines[i].strip())
                    i += 1
                out[key] = " ".join(p for p in folded if p) if val.startswith(">") else "\n".join(folded).strip()
                continue
            out[key] = val.strip("\"'")
        i += 1
    return out


def is_blocked_name(name: str) -> bool:
    for pat in BLOCKED_SKILL_PATTERNS:
        if pat.endswith("*"):
            if name.startswith(pat[:-1]):
                return True
        elif name == pat:
            return True
    return False


def validate_skill_dir(skill_dir: pathlib.Path) -> list[str]:
    errors: list[str] = []
    skill_name = skill_dir.name

    if is_blocked_name(skill_name):
        errors.append(f"{skill_name}: blocked out-of-scope or product skill name")

    nested = [p for p in skill_dir.rglob("SKILL.md") if p != skill_dir / "SKILL.md"]
    if nested:
        errors.append(f"{skill_name}: nested SKILL.md files break 1-level discovery: {[str(p.relative_to(skill_dir)) for p in nested]}")

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"{skill_name}: missing SKILL.md")
        return errors

    try:
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{skill_name}: invalid YAML frontmatter ({exc})")
        return errors

    fm_name = str(fm.get("name", "")).strip()
    fm_desc = str(fm.get("description", "")).strip()

    if not fm_name:
        errors.append(f"{skill_name}: frontmatter missing 'name'")
    elif fm_name != skill_name:
        errors.append(f"{skill_name}: frontmatter name {fm_name!r} != directory name {skill_name!r}")
    elif not NAME_RE.fullmatch(fm_name) or len(fm_name) > 64:
        errors.append(f"{skill_name}: invalid skill name {fm_name!r} (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars)")

    if not fm_desc:
        errors.append(f"{skill_name}: frontmatter missing 'description'")
    elif len(fm_desc) > 1024:
        errors.append(f"{skill_name}: description length {len(fm_desc)} exceeds 1024 chars")

    # Validate relative links inside Markdown files
    for md_file in sorted(skill_dir.rglob("*.md")):
        if md_file.name == "software-factory.md":
            continue
        txt = md_file.read_text(encoding="utf-8", errors="replace")
        # Strip fenced code blocks so regexes/examples in code aren't treated as links
        cleaned = re.sub(r"```.*?```", "", txt, flags=re.S)
        for target in LINK_RE.findall(cleaned):
            target = target.strip().split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_path = target.split("#", 1)[0]
            if not rel_path:
                continue
            resolved = (md_file.parent / rel_path).resolve()
            try:
                resolved.relative_to(skill_dir.resolve())
            except ValueError:
                errors.append(f"{md_file.relative_to(REPO_ROOT)}: link {target!r} escapes skill directory")
                continue
            if not resolved.exists():
                errors.append(f"{md_file.relative_to(REPO_ROOT)}: broken relative link {target!r}")

    # Scan files for leaks / non-portable refs
    for fpath in sorted(skill_dir.rglob("*")):
        if not fpath.is_file():
            continue
        if fpath.name in {"LICENSE", "LICENSE.txt", "LICENSE-schemas"}:
            continue
        if fpath.suffix.lower() not in TEXT_SUFFIXES:
            continue
        txt = fpath.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(txt.splitlines(), 1):
            for label, rx in LEAK_PATTERNS:
                m = rx.search(line)
                if m:
                    errors.append(
                        f"{fpath.relative_to(REPO_ROOT)}:{lineno}: {label} ({m.group(0)!r})"
                    )
    return errors


def validate_manifests(skill_names: set[str]) -> list[str]:
    errors: list[str] = []
    manifests = [
        REPO_ROOT / ".claude-plugin" / "marketplace.json",
        REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
    ]
    for manifest_path in manifests:
        if not manifest_path.is_file():
            errors.append(f"Missing manifest: {manifest_path.relative_to(REPO_ROOT)}")
            continue
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{manifest_path.relative_to(REPO_ROOT)}: invalid JSON ({exc})")
            continue
        listed: set[str] = set()
        for plugin in data.get("plugins", []):
            for rel in plugin.get("skills", []):
                p = (REPO_ROOT / rel).resolve()
                if not (p / "SKILL.md").is_file():
                    errors.append(f"{manifest_path.relative_to(REPO_ROOT)}: missing SKILL.md for {rel!r}")
                listed.add(p.name)
        missing = sorted(skill_names - listed)
        if missing:
            errors.append(f"{manifest_path.relative_to(REPO_ROOT)}: unlisted skills in marketplace: {missing}")
    return errors


def main() -> None:
    if not SKILLS_DIR.is_dir():
        sys.exit(f"Missing skills directory: {SKILLS_DIR}")

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        sys.exit("No skill directories found under skills/")

    errors: list[str] = []
    for sdir in skill_dirs:
        errors.extend(validate_skill_dir(sdir))

    errors.extend(validate_manifests({p.name for p in skill_dirs}))

    if errors:
        print(f"FAIL: {len(errors)} validation error(s) across {len(skill_dirs)} skills:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

    print(f"PASS: {len(skill_dirs)} skills validated cleanly (spec, links, manifests, 0 leak hits)")


if __name__ == "__main__":
    main()
