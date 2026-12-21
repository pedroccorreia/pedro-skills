---
name: receiving-code-review
description: >-
  Evaluates incoming human or CI bot code review comments against the
  actual source code and tests before making edits, fixing real defects and
  replying with path:line evidence on false positives. Use when addressing PR
  review feedback or automated reviewer findings. Don't use
  to self-review your own diff before opening a PR (use
  review-and-simplify-changes).
---

# Evidence-First Code Review Response (`receiving-code-review`)

Apply the same correctness bar as `review-and-simplify-changes` (verify spec & invariants, check boundary error paths, and reject test lies).

## Workflow
1. **Verify before agreeing**: Never blindly implement a review comment (human or bot) without reading the cited `path:line` and surrounding callers. Reviewers frequently lack full file context.
2. **Classify each comment**:
   - **Valid bug / invariant gap / clarity win**: Fix at the root cause, add/update the test, and rerun verification.
   - **False positive / breaks an invariant**: Leave the code intact and draft a concise, respectful reply citing exact `path:line` and test evidence.
   - **Ambiguous product/architecture preference**: Ask the user before rewriting.
3. **Bot nit-loop cap**: Stop chasing automated review-bot style nitpicks after Pass 3 if tests and documented repo standards already pass; surface remaining bot nits for user call.
