---
name: using-git-worktrees
description: >-
  Creates an isolated Git branch and worktree outside the main checkout and
  verifies baseline dependencies and tests work before editing. Use when dirty
  working-tree edits would conflict, when isolating an experimental spike, or
  when explicitly asked to work in a Git worktree. Don't use for small
  single-file edits that do not conflict with your current working tree.
---

# Isolated Git Worktrees (`using-git-worktrees`)

Read [references/worktree-recipes.md](references/worktree-recipes.md) if environment setup, `.env` linking, or cleanup ownership is non-trivial.

## Workflow
1. **Inspect base repo**: Run `git status -sb` and `git branch --show-current`. Pick a sibling directory outside the repo tree (e.g., `../<repo>-wt-<slug>`) so nested `.git` watchers never collide.
2. **Create worktree & branch**: `git worktree add -b <branch> <wt-path> <base-ref>`.
3. **Verify clean baseline**: Check dependency links (`.venv` / `node_modules` / `.env.example`) and run the fast baseline test command inside `<wt-path>` before making changes so pre-existing failures are never confused with your edits.
