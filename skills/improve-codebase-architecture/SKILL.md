---
name: improve-codebase-architecture
description: >-
  Audits codebase git hotspots for shallow pass-through wrappers, leaking module
  seams, scattered invariants, and high agent navigation overhead, presenting
  visual Before/After deepening candidates before grilling on the chosen one.
  Use when asked to review or improve codebase architecture, modularity, or
  maintainability. Don't use during Pass 1 feature coding (use engineering).
---

# Deep-Module Architecture Audit (`improve-codebase-architecture`)

Read [references/agent-friendly-review.md](references/agent-friendly-review.md) and print `refs: agent-friendly-review.md`.

## Workflow
1. **Scope to real churn (YAGNI)**: Unless the user named a target package, inspect `git log --stat -n 40` to focus on high-churn hotspots and read any existing `ADR` / `GLOSSARY.md` files first.
2. **Explore organically (read-only)**: Dispatch an `explorer` or `architect` subagent to find where understanding one change requires hopping across 5+ shallow files, where interfaces are as complex as implementations, or where invariants are split across callers. Apply the **deletion test**: would merging/deleting a layer concentrate complexity cleanly?
3. **Present Before/After Candidates**: Render an artifact (`Strong` | `Worth exploring` | `Speculative`) showing involved files, friction, proposed deepened module boundary, Before/After Mermaid diagram, and testability gain. Stop and ask which candidate the user wants to explore via `grill-me`.
