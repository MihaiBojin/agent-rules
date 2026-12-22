#!/usr/bin/env bash
# Codex loads the shared rules through AGENTS.md.
set -uo pipefail

personal="$HOME/.codex/agent-rules-personal.md"
[ -s "$personal" ] && [ -f "$personal" ] && [ -r "$personal" ] || exit 0
command -v jq >/dev/null 2>&1 || exit 0

jq -Rs '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: .}}' < "$personal" || exit 0
