# Worktree Environment & Cleanup Notes
- **Python (`uv`)**: `uv sync` in the worktree uses the hardlinked global uv cache in seconds without sharing mutable `.venv` state.
- **Node**: Avoid symlinking `node_modules` across branches when `package.json` differs; use `pnpm install --prefer-offline` or `npm ci`.
- **Safe removal**: Check `git -C <wt-path> status --porcelain` is empty before running `git worktree remove <wt-path>`.
