#!/usr/bin/env sh
# Usage: MIND=~/my-mind ./ask.sh "question"  — sends CORE + AGENTS + question to a local model.
MIND="${MIND:-$HOME/my-mind}"
MODEL="${MODEL:-mymind}"
{ printf '## CORE.md\n'; cat "$MIND/CORE.md"; printf '\n## AGENTS.md\n'; cat "$MIND/AGENTS.md"; printf '\n## Question\n%s\n' "$*"; } \
  | ollama run "$MODEL"
