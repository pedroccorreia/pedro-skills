---
name: finishing-a-development-branch
description: >-
  Runs the final branch wrap-up after verification and Pass 2 review pass:
  drafts the PR via describe-pr, gates git push and merge on explicit user
  approval, and cleans up temporary worktrees. Use when asked to finish a
  branch, open/merge a PR, or clean up merged worktrees. Don't use when no
  branch, PR, or merge action was requested.
---

# Finishing a Development Branch (`finishing-a-development-branch`)

## Workflow
1. **Final Gate Check**: Confirm `git status -sb` has no unintended untracked artifacts, the test suite is green, and Pass 2 (`review-and-simplify-changes`) completed cleanly.
2. **Prepare PR / Merge Options**: Draft the description via `describe-pr` and confirm the user's chosen action (`Open PR`, `Local merge`, `Keep branch as-is`, or `Discard`), requiring explicit user approval before `git push` or `gh pr merge` (unless already explicitly granted in the prompt).
3. **Clean Up Merged Worktrees**: After a confirmed merge, run [scripts/cleanup-merged.sh](scripts/cleanup-merged.sh) `--dry-run` (then `--apply` if approved) to prune merged temporary worktrees safely.
