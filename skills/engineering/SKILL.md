---
name: engineering
description: >-
  Default implementation workflow for understood software engineering changes
  using three risk-sized gates (Grill, Shape, Verify), tracer-bullet Slice 0,
  vertical red-green TDD slices in Pass 1, and independent Pass 2 diff review.
  Use when implementing, refactoring, planning, or researching code, scripts,
  Terraform, or technical specs where any bug root cause is already understood.
  Don't use for unknown-cause failures (use debugging), standalone test-suite
  audits (use improve-test-suite), or non-coding tasks.
---

# Engineering Implementation Loop (`engineering`)

## Step 1: Size the Three Gates
Classify the task before editing code:
1. **Grill Gate**: Are user-owned product or one-way architectural choices unsettled?
   - *Yes* -> run `grill-me` first. *No* -> `grill=settled`.
2. **Shape Gate**:
   - *Localized two-way change* (`<= 3` files, reversible) -> `shape=local` (skip architect).
   - *Cross-module contract or new subsystem* -> `shape=architect` (`1` `architect` seat or optional upstream `architect` skill — see [references/external-skills.md](references/external-skills.md)).
   - *High-cost one-way door* (public API, core ledger/schema, auth model) -> `shape=2-architects+judge` (`2` competing `architect` subagents + `judge`).
3. **Verify Gate**: Identify the exact test/build/proof command (`verify=<cmd>`). If the repo has no runnable check, note `project-verification`.

## Step 2: Load Matching References Only (`refs:`)
Load **only** the references triggered by this task, then print `refs: <names | none (local 2-way)>` and `gates: grill=...; shape=...; verify=...`:
- Greenfield feature, multi-slice plan, or Shape != local -> [references/feature-shape.md](references/feature-shape.md)
- Module boundaries, APIs, trust seams, or invariant types -> [references/boundary-design.md](references/boundary-design.md)
- Money, durable state, retries, queues, webhooks, or concurrency -> [references/state-and-effects.md](references/state-and-effects.md)
- Tightly coupled, under-tested, or legacy code -> [references/legacy-change.md](references/legacy-change.md)
- Schema migrations, rolling deploys, or public SDK/API changes -> [references/compatibility-and-delivery.md](references/compatibility-and-delivery.md)
- Auth, untrusted inputs, sandboxes, secrets, or permissions -> [references/security.md](references/security.md)
- Latency SLOs, hot loops, batch memory, or query plans -> [references/performance-and-capacity.md](references/performance-and-capacity.md)
- Evidence bar & independent verification -> [references/proof.md](references/proof.md)
- Multi-session/multi-part durable plan -> [references/durable-plan.md](references/durable-plan.md)
- Escalating to 0-token 3P specialist skills (TLA+, `interrogate`, `prototype`, `blast-radius`) -> [references/external-skills.md](references/external-skills.md)

## Step 3: Pass 1 - Tracer Bullet & Vertical Red-Green Slices
- **Slice 0 (Tracer Bullet)**: Build the thinnest end-to-end path wired through real boundaries with a failing-then-passing behavioural test (`test-design`).
- **Subsequent Vertical Slices**: Add behaviour one verifiable slice at a time (or fan out disjoint file lanes to isolated `implementer` subagents if supported). Skip premature style polishing during Pass 1 so context stays focused on correctness.

## Step 4: Pass 2 - Independent Review, Proof & Simplification
- Run the full verification command (`verifier` subagent or direct command).
- For non-trivial diffs, run `review-and-simplify-changes` (Pass 2) and inspect the final diff directly before reporting completion.
