#!/usr/bin/env bash
# Install sci-autoresearch as a standard Agent Skill across Antigravity, Claude Code, Codex, or custom paths.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="sci-autoresearch"
TARGET="${1:-antigravity}"

case "$TARGET" in
  antigravity)
    DEST="$HOME/.gemini/config/skills/$SKILL_NAME"
    ;;
  claude)
    DEST="$HOME/.claude/skills/$SKILL_NAME"
    ;;
  codex)
    DEST="$HOME/.codex/skills/$SKILL_NAME"
    ;;
  agents)
    DEST="$HOME/.agents/skills/$SKILL_NAME"
    ;;
  *)
    DEST="$TARGET/$SKILL_NAME"
    ;;
esac

mkdir -p "$DEST"
cp "$REPO_DIR/SKILL.md" "$DEST/SKILL.md"
cp -R "$REPO_DIR/references" "$DEST/"
cp -R "$REPO_DIR/scripts" "$DEST/"
cp -R "$REPO_DIR/templates" "$DEST/"
chmod +x "$DEST/scripts/sci_research.py"

echo "Installed '$SKILL_NAME' skill to: $DEST"
echo "Test CLI: python3 \"$DEST/scripts/sci_research.py\" --help"
