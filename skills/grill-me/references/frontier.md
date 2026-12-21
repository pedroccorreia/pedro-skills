# Dependency-Frontier Grilling Rules

## 1. Facts vs User Decisions
- **Agent-owned (lookup, never ask)**: Existing function signatures, callers, database column types, framework versions, existing flags, test runners, CI workflows.
- **User-owned (ask on the frontier)**:
  - Product semantics when edge cases conflict (e.g., drop vs dead-letter vs block on queue overflow).
  - One-way doors (public API shape, persistent schema layout, cross-service auth boundary).
  - Rollout & compatibility appetite (breaking cutover vs dual-read/write migration).

## 2. Frontier Ordering
Map open choices as a dependency tree:
- **Round 1**: Root architectural or behavioural choices whose answers prune whole subtrees.
- **Round 2+ (only if needed)**: Follow-up choices unlocked by Round 1 answers. Aim for 1 round on medium tasks and at most 2 rounds on large designs.

## 3. Question Format
Keep each question scannable:
```markdown
**Q1. <Decision title>** - <1-2 sentence trade-off context>
- **A (Recommended)**: <Option + concrete invariant/benefit>
- **B**: <Alternative + when to pick it>
```
If open decisions belong to external stakeholders rather than the user in chat, offer a structured stakeholder questionnaire (or the upstream `to-questionnaire` skill).
