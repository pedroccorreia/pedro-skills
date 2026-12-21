---
name: review-and-simplify-changes
description: >-
  Runs an independent two-axis Pass 2 diff review (Spec conformance and
  Standards/simplification), checking for logic bugs, test lies, and dead
  wrappers, capped at 2 refinement rounds. Use before declaring non-trivial
  implementation work complete, when asked to review uncommitted or branch
  changes, or when simplifying a working diff. Don't use for addressing external
  teammate PR comments (use receiving-code-review).
---

# Independent Diff Review & Simplification (`review-and-simplify-changes`)

Read [references/coding-standards.md](references/coding-standards.md) and (when delegating to `reviewer`) [references/delegated-review.md](references/delegated-review.md). Print `refs: coding-standards.md[, delegated-review.md]`.

## Workflow (Capped at 2 Rounds)
1. **Pin the diff & spec**: Resolve `git diff <base>...HEAD` (or working-tree diff) and identify the originating prompt/plan/spec.
2. **Dispatch independent `reviewer` (`model: pro`)**:
   - Pass the diff command, touched file list, spec summary, and the checklist in `references/coding-standards.md`.
   - Keep **Axis A (Spec & Correctness)** separate from **Axis B (Standards & Simplification)** so clean style never masks missing/wrong behaviour.
   - For high-blast-radius changes, optionally pair with an adversarial review pass (or the upstream `interrogate` skill).
3. **Verify every finding against source**: Read each cited `path:line` directly. Discard invented issues; log pre-existing out-of-scope tech debt separately without scope-creeping the diff.
4. **Apply 1 Refiner Wave & Re-Verify (Round 2)**: Fix accepted defects, delete speculative abstractions or dead wrappers, rerun tests via `verifier`, and stop once clean (max 2 rounds).
