---
name: project-verification
description: >-
  Interviews a repository to create or maintain repeatable end-to-end
  verification runbooks (proof.md or .agents/skills/verify-<app>/SKILL.md) that
  launch, health-check, exercise real user flows, capture evidence, and clean up.
  Use when a repo lacks a scripted way to prove CLI, API, or UI behaviour or
  when an existing verification recipe has drifted. Don't use merely to run an
  already-working test command (use verifier).
---

# Project Verification Runbooks (`project-verification`)

Print `refs: <authoring.md | maintenance.md>`:
- Creating a new verification recipe -> [references/authoring.md](references/authoring.md)
- Repairing or updating a drifted recipe -> [references/maintenance.md](references/maintenance.md)

## Workflow
1. **Interview the repo, not the user**: Inspect `README`, `Makefile`, `pyproject.toml`, `package.json`, CI workflows, and entrypoints to determine: Surface (CLI / API / Web UI), Launch command, Readiness signal, Programmatic driver (`pytest`, `curl`, Playwright), Evidence location, and Teardown.
2. **Author `proof.md` (or `.agents/skills/verify-<app>/SKILL.md`)**: Document `Launch`, `Doctor` (read-only health/version check), `Drive` (real user journey, zero internal test-only setters), `Evidence`, and `Cleanup` (kills only PIDs started by this run; preserves proof output).
3. **Prove the recipe end-to-end**: Execute your own instructions once (`Launch -> Doctor -> Drive 1 journey -> Verify surviving evidence -> Cleanup`) before handing it over.
