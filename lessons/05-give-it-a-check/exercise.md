# Exercise 05: Lab 05, reproduce, then fix

```bash
uv run tools/lab.py start 05
cd practice/ledgerly
cat ISSUE.md
claude
```

1. Ask for a regression test **first**, in `tests/test_settle_regression.py`,
   and ask to see it fail. Don't let the fix come before the failure.
2. Then the fix, and the whole suite.
3. Ask for the commands and their output.
4. Read the diff. Is the fix the smallest change that explains the bug? Did
   any existing test change?

```bash
uv run tools/lab.py check 05
```

The check runs your test against the original code. If it passes there, it
does not reproduce the bug.

**Try this too.** Commit your work, run
`uv run tools/lab.py start 05 --again` for a clean copy on a new branch, and
in a new session say only `fix the bug in ISSUE.md`. Did it write a test? Does that test fail on the
old code? Run the check and see.
