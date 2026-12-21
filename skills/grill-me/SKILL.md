---
name: grill-me
description: >-
  Walks through open user-owned product, design, and architectural decisions in
  dependency-frontier batches with recommended defaults before coding starts,
  handing settled choices into a Markdown plan for inline review. Use
  when open user choices affect behaviour, one-way architecture, or rollout
  risk, or when the user types /grill-me on a software or architecture task.
  Don't use for factual questions the codebase already answers.
---

# Dependency-Frontier Design Interview (`grill-me`)

Read [references/frontier.md](references/frontier.md) in full before asking any question.

## Workflow
1. **Check facts in code first**: Never ask the user what the repository, config, or environment already answers. Inspect repository files, configs, and search results (or use an `explorer` subagent) to resolve codebase facts first.
2. **Compute the current decision frontier**: Identify only the user-owned choices (behavioural trade-offs, one-way architectural doors, rollout/migration tolerance, scope boundaries) whose prerequisites are already settled.
3. **Ask one round at a time with recommended defaults**:
   - Group independent frontier questions into a single numbered batch (`Q1`, `Q2`, ...).
   - Provide a clear `(Recommended)` default with a one-line rationale on every question so a simple "yes" or "defaults" settles the round.
   - Hold downstream questions that depend on unsettled answers for the next round.
4. **Hand off to an inline-commentable plan**: Once the decision frontier is empty, write a concise Markdown implementation plan artifact (`RequestFeedback: true`) capturing settled contracts, Slice 0 tracer bullet, and verification steps so the user can leave inline comments or click **Proceed**.
