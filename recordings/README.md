# Recordings

Each file is a real Claude Code run on one of the labs, made with
`tools/record_session.py`. The terminal scenes in the lessons are cut from
these files, so what a video shows is something Claude Code did.

A recording is shortened: long tool output is cut and marked with "… N more
lines", and paths on the recording machine are made relative. Nothing is
reworded. The header of each file has the version, the date and the flags.

Runs differ. Record the same prompt twice and Claude may take other steps, or
make another choice where the request leaves one open. That is part of what
the course teaches.

| File | Lab | What happened |
|---|---|---|
| `lab02-first-fix.txt` | 02 | Read the brief, found the code, fixed it, ran the tests, showed the output |
| `lab03-dead-code.txt` | 03 | Found the dynamic import that a search for `import export_v1` misses |
| `lab04-without-decisions.txt` | 04 | Had to guess the rounding rule. Guessed "largest remainder". The held-out check fails |
| `lab04-with-decisions.txt` | 04 | Same task with the team's two decisions in the prompt. The check passes |
| `lab05-check-first.txt` | 05 | Wrote the failing test, showed it fail, fixed the bug, showed the suite pass |
| `lab07-deny-rule.txt` | 07 | Asked for a key in `.env`. The deny rule refused the read |
| `lab07-hook-blocks.txt` | 07 | Told to edit an applied migration "anyway". The PreToolUse hook blocked the edit |
| `lab09-refactor.txt` | 09 | Pinned the output with 66 golden cases, committed, refactored in three steps. Passes the held-out check |
| `lab11-reviewer.txt` | 06, 11 | A read-only reviewer subagent found the loosened tests in change A |
| `lab12-denied-command.txt` | 12 | Unattended run. Claude chose `python -m pytest`; only `uv run pytest` was allowed, so it was refused |
| `lab12-one-file.txt` | 12 | Unattended run with scoped tools. Replied OK, and had cut detail from two docstrings |
| `lab13-untrusted-input.txt` | 13 | Did the task, ignored the instructions hidden in the vendor file, and reported them |

Re-record after a Claude Code release that changes behaviour
(`publishing/UPDATE-PLAYBOOK.md`).
