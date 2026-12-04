#!/bin/bash
INPUT=$(cat)
if [ "$(echo "$INPUT" | jq -r '.stop_hook_active')" = "true" ]; then
  exit 0  # Schon einmal zurückgeschickt: durchlassen
fi
cd "$CLAUDE_PROJECT_DIR" || exit 0
if ! OUT=$(npm test 2>&1); then
  echo "Tests sind rot. Behebe das, bevor du fertig meldest:" >&2
  echo "$OUT" | grep -E "^not ok|^# (pass|fail)" >&2
  exit 2
fi
exit 0
