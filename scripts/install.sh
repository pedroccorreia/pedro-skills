#!/usr/bin/env bash
set -euo pipefail

# Install skills from a local clone of pedro-skills into Antigravity, Claude Code,
# Gemini CLI, or custom agent skill directories.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILLS_SRC="$REPO_ROOT/skills"

AGENT="all"
SCOPE="project"
LINK_MODE=0
FORCE=0
SELECTED_SKILLS=()

usage() {
  cat <<'EOF'
Usage: install.sh [options]

Options:
  --agent <name>    antigravity | claude | gemini | jetski | all (default: all)
  --scope <scope>   project | global (default: project)
  --skill <name>    Install only a specific skill (repeatable; default: all)
  --link            Symlink from this local clone instead of copying
  --force           Replace existing non-symlink target directories
  -h, --help        Show this help text
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent)
      AGENT="${2:?missing value for --agent}"
      shift 2
      ;;
    --scope)
      SCOPE="${2:?missing value for --scope}"
      shift 2
      ;;
    --skill)
      SELECTED_SKILLS+=("${2:?missing value for --skill}")
      shift 2
      ;;
    --link)
      LINK_MODE=1
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

case "$SCOPE" in
  project|global) ;;
  *) echo "Invalid --scope: $SCOPE (use project or global)" >&2; exit 1 ;;
esac

TARGETS=()
add_target() {
  local dir="$1"
  local existing
  for existing in "${TARGETS[@]:-}"; do
    [[ "$existing" == "$dir" ]] && return 0
  done
  TARGETS+=("$dir")
}

resolve_targets() {
  local agent_name="$1"
  case "$agent_name:$SCOPE" in
    antigravity:project) add_target "$PWD/.agents/skills" ;;
    antigravity:global)  add_target "$HOME/.gemini/antigravity/skills" ;;
    claude:project)      add_target "$PWD/.claude/skills" ;;
    claude:global)       add_target "$HOME/.claude/skills" ;;
    gemini:project)      add_target "$PWD/.gemini/skills" ;;
    gemini:global)       add_target "$HOME/.gemini/skills" ;;
    jetski:project)      add_target "$PWD/.agents/skills" ;;
    jetski:global)       add_target "$HOME/.gemini/config/skills" ;;
    *) echo "Invalid agent/scope: $agent_name:$SCOPE" >&2; exit 1 ;;
  esac
}

if [[ "$AGENT" == "all" ]]; then
  resolve_targets antigravity
  resolve_targets claude
  resolve_targets gemini
  [[ "$SCOPE" == "global" ]] && resolve_targets jetski
else
  IFS=',' read -ra AGENT_LIST <<< "$AGENT"
  for a in "${AGENT_LIST[@]}"; do
    resolve_targets "$a"
  done
fi

SKILLS_TO_INSTALL=()
if [[ ${#SELECTED_SKILLS[@]} -gt 0 ]]; then
  for s in "${SELECTED_SKILLS[@]}"; do
    if [[ ! -f "$SKILLS_SRC/$s/SKILL.md" ]]; then
      echo "Skill not found: $s" >&2
      exit 1
    fi
    SKILLS_TO_INSTALL+=("$s")
  done
else
  for d in "$SKILLS_SRC"/*/; do
    [[ -f "${d}SKILL.md" ]] && SKILLS_TO_INSTALL+=("$(basename "$d")")
  done
fi

installed=0
skipped=0

for target_root in "${TARGETS[@]}"; do
  mkdir -p "$target_root"
  for skill in "${SKILLS_TO_INSTALL[@]}"; do
    src="$SKILLS_SRC/$skill"
    dst="$target_root/$skill"

    if [[ -L "$dst" ]]; then
      rm "$dst"
    elif [[ -e "$dst" ]]; then
      if [[ $FORCE -eq 1 ]]; then
        rm -rf "$dst"
      else
        echo "SKIP (exists, pass --force to replace): $dst"
        skipped=$((skipped + 1))
        continue
      fi
    fi

    if [[ $LINK_MODE -eq 1 ]]; then
      ln -s "$src" "$dst"
    else
      cp -R "$src" "$dst"
    fi
    installed=$((installed + 1))
  done
done

echo "Done: installed=$installed skipped=$skipped mode=$([[ $LINK_MODE -eq 1 ]] && echo link || echo copy) scope=$SCOPE"
