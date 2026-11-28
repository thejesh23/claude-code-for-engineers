# Lesson 05: Give Claude a check to run

**Time:** 3 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 05`

Claude stops when the work looks done. If nothing it can run tells it whether
the work *is* done, "looks done" is all it has. That makes you the test
suite, and every mistake waits until you happen to notice it.

Give it something that comes back pass or fail, and it closes the loop
itself: change, run, read the failure, fix, run again.

## What counts as a check

Anything Claude can run and read:

- a test file;
- a build's exit code;
- a linter or a typecheck;
- a script that compares output with a saved copy;
- a screenshot next to a mockup.

## Reproduce first

For a bug, the best check is a test that fails **because of the bug**, written
before the fix. In
[`recordings/lab05-check-first.txt`](../../recordings/lab05-check-first.txt)
the prompt asks for exactly that order:

```text
Read ISSUE.md. First write a regression test in tests/test_settle_regression.py
that fails because of this bug. Run it with 'uv run pytest' and show me the
failure. Then fix the bug and run the whole suite. Show me the commands you ran
and their output as evidence.
```

Why the order matters: a test written after the fix tends to check what the
new code does. It can pass with the bug still there. The lab check tests
this directly. It runs **your** test against the **old** code, and it must
fail.

## How strict to make the check

From "Claude decides" to "Claude Code enforces":

| Where | Example | Who decides it is done |
|---|---|---|
| In the prompt | "run the settle tests and keep going until they pass" | Claude |
| A goal | `/goal all tests in tests/ pass and ruff is clean` | A separate model, after every turn |
| A Stop hook | runs `pytest`; exit code 2 sends Claude back to work | Claude Code, every time |
| A fresh reviewer | `/code-review` reads the diff without your conversation | Someone who didn't write it |

Most tasks need only the first. `/goal` earns its place on long runs you are
not watching. The Stop hook is Lesson 07.

## Ask for evidence

"All tests pass" tells you very little. Ask for the command and its output.
Reading output is faster than re-running the check, and for a session you
did not watch it is the only evidence you have.

Now the [exercise](exercise.md).
