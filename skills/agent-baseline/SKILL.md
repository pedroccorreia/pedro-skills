---
name: agent-baseline
description: >-
  Audits and designs AI agents, ADK apps, MCP servers, and local AI coding
  agent harnesses against Agent Baseline (agentbaseline.org - 6 security outcomes, 35
  controls, 4 Software Factory boundaries, and Level 1-3 autonomy tiers). Use
  when running /agent-baseline, designing or reviewing agent/MCP architectures,
  checking CON-02 lethal-trifecta risks, or verifying RES-05 lockfile hashes.
  Don't use for non-agent cloud customer org posture, VPC-SC dry-runs, or CAIQ
  questionnaires (use dedicated cloud posture or compliance tools instead).
---

# Agent Baseline Security & Software Factory Skill (`agent-baseline`)

Print `refs: <loaded files>` before designing, reviewing, or running an audit:
- Designing or reviewing agent sandboxes, MCP egress, supply chain, IAM, or `CON-02` toxic capability combinations -> [references/four-boundaries-and-trifecta.md](references/four-boundaries-and-trifecta.md)
- Mapping Level 1 (Human-Orchestrated), Level 2 (Workflow-Orchestrated), or Level 3 (Agent-Orchestrated) control gates -> [references/level-1-to-3-checklist.md](references/level-1-to-3-checklist.md)
- Canonical machine-readable 35-control spec (load only when mapping exact control IDs) -> [assets/controls.yaml](assets/controls.yaml)

## Workflow
1. **Run the deterministic auditor first**:
   - **Local AI coding harness (`Level 1`)**:
     `python3 scripts/audit_baseline.py --target harness`
   - **Agent / ADK / MCP repository (`Level 2/3`)**:
     `python3 scripts/audit_baseline.py --target repo --path <repo_dir>`
2. **Evaluate external enforcement (*"The agent proposes, policy authorises, infrastructure enforces"*)**:
   - Never rely on advisory system prompts as a security boundary. Verify that sandbox, network egress, credential injection, and supply-chain checks hold even if the model is prompt-injected.
3. **Report gaps by Control ID**: Present the Unicode outcome scorecard from `audit_baseline.py` alongside concrete architecture or code fixes citing `DIS-*`, `CON-*`, `AUT-*`, `OBS-*`, `VAL-*`, and `RES-*` IDs.
