---
name: codebase-investigation
description: >-
  Runs a strictly read-only investigation of unfamiliar code, call paths, state
  ownership, or design history and returns an architectural explanation with
  exact path:line citations. Use when asked how a subsystem works, why a design
  exists, where a change belongs, or how a request flows across services. Don't
  use for single-symbol lookups, active bug diagnosis (use debugging), or making
  code edits (use engineering).
---

# Read-Only Codebase Investigation

 Print `refs: <loaded files | none (direct trace)>` before delegating or summarising.

## Reference Routing
- Historical rationale, `git log -S` archaeology, or disputed intent -> read [references/historical-evidence.md](references/historical-evidence.md).
- Onboarding walkthrough or teaching request -> read [references/teaching.md](references/teaching.md).

## Workflow
1. **Stay strictly read-only**: Do not modify files, stage commits, or mutate state.
2. **Map entrypoints & state owners**:
   - For small areas (`<= 5` files), trace directly with `git grep -n` or `rg` and bounded file reads.
   - For broad subsystems or cross-package flows, dispatch one or more read-only `explorer` subagents with concrete entrypoints and require `path:line` + quoted snippets.
3. **Verify citations**: Spot-check critical subagent `path:line` claims directly in source before synthesising.
4. **Synthesise**: Present `(a)` mental model & boundary map, `(b)` step-by-step control/data flow with clickable `file://` line-range links, and `(c)` invariants / sharp edges callers must respect. If a diagram clarifies the flow, pair with `show-me`.
