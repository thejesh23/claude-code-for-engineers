#!/bin/bash
# Lab 12: one unattended Claude Code run per file.
set -euo pipefail

for file in ledgerly/*.py; do
  claude -p "Give every public function in $file a one-line docstring that starts with a verb. Change nothing else. Run the tests. Reply OK or FAIL." \
    --allowedTools "Read,Edit,Bash(uv run pytest *)" \
    --permission-mode dontAsk \
    --max-turns 20
done
