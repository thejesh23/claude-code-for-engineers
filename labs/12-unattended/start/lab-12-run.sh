#!/bin/bash
# Lab 12: one unattended Claude Code run per file. Finish the claude command.
set -euo pipefail

for file in ledgerly/*.py; do
  claude -p "Give every public function in $file a one-line docstring that starts with a verb. Change nothing else. Reply OK or FAIL."
done
