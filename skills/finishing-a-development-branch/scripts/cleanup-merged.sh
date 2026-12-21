#!/usr/bin/env bash
# Safely lists (or removes with --apply) clean Git worktrees whose branch is already merged into main/master.
set -euo pipefail

MODE="dry-run"
if [[ "${1:-}" == "--apply" ]]; then
  MODE="apply"
fi

BASE_BRANCH=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@^refs/remotes/origin/@@' || echo "main")
MAIN_WT=$(git worktree list --porcelain | awk '/^worktree / {print $2; exit}')

git worktree list --porcelain | awk '
  /^worktree / { wt=$2; br="" }
  /^branch /   { br=$2; sub(/^refs\/heads\//, "", br); print wt "	" br }
' | while IFS=$'	' read -r wt br; do
  [[ "$wt" == "$MAIN_WT" || -z "$br" || "$br" == "$BASE_BRANCH" ]] && continue
  if [[ -n "$(git -C "$wt" status --porcelain 2>/dev/null)" ]]; then
    echo "[SKIP dirty] $wt ($br)"
    continue
  fi
  if git merge-base --is-ancestor "$br" "$BASE_BRANCH" 2>/dev/null; then
    if [[ "$MODE" == "apply" ]]; then
      git worktree remove "$wt"
      git branch -d "$br"
      echo "[REMOVED] $wt ($br)"
    else
      echo "[DRY-RUN removable] $wt ($br merged into $BASE_BRANCH)"
    fi
  else
    echo "[KEEP unmerged] $wt ($br)"
  fi
done
