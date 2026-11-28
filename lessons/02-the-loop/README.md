# Lesson 02: The loop: your first fix in code you didn't write

**Time:** 3 minute video · 20 minute lab
**Lab:** `uv run tools/lab.py start 02`

Claude Code is a loop around a model. The model decides; tools act; each
result feeds the next decision.

1. **Gather context.** Read files, search, run a command to see what happens.
2. **Take action.** Edit a file, run a command.
3. **Verify.** Run the tests, read the output.

Then again, until the task is done or you stop it. You are part of the loop:
you can interrupt at any point.

Two words matter for the rest of the course:

- **The model** (Claude) reasons. When the docs say "Claude decides", this is it.
- **The harness** (Claude Code) is everything around the model: the tools, the
  permission checks, the hooks, the settings. The harness does what it is
  configured to do, every time. The model usually does what you asked.

## Watch one run

[`recordings/lab02-first-fix.txt`](../../recordings/lab02-first-fix.txt) is a
real run of this lab. The prompt was one sentence:

```text
Read LAB.md and do what it asks. When you are done, show me the test output as evidence.
```

Every recording in this course was made the same way: `claude -p` (one run,
no person answering prompts), `--permission-mode acceptEdits`, and a short
list of allowed commands, on the account's default model. The header of each
file has the exact flags. So when a recording shows a command being refused,
that is those flags at work. In your own interactive session, in auto mode,
the same command would usually just run.

Read the transcript and find the three phases. Notice:

- It guessed a path (`src/ledgerly/money.py`), got "No such file", and
  searched. Wrong guesses are normal; the loop corrects them.
- It tried a shell command that needed approval, was refused, and switched to
  the Edit tool. That was the harness, not the model.
- It did more than the test asked. The test has one example. The fix accepts
  well-formed separators and still rejects `1,2,3`.
- It ended with evidence: the command and its output.

## Where sessions start

Interactive sessions in a terminal start in **auto mode**: Claude works
without asking, and a separate classifier model checks each action first.
`Shift+Tab` cycles through the modes. Lesson 08 covers when to change it.

## Your turn

```bash
uv run tools/lab.py start 02
cd practice/ledgerly
claude
```

Then do the [exercise](exercise.md).
