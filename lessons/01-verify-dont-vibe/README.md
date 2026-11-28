# Lesson 01: Verify, don't vibe: how this course works

**Time:** 3 minute video · 15 minute setup
**You'll need:** a terminal, git, [uv](https://docs.astral.sh/uv/) and Claude Code

Claude Code can change a codebase faster than you can read the change. That
is the whole problem. Your name is on the commit, so the job is no longer
typing the code. The job is making sure the code is right.

This course is about that job. It is short, and almost all of it happens in
a terminal.

## What is different here

| | |
|---|---|
| **Existing code** | You work on Ledgerly, a small project with tests, a legacy corner and problems nobody has found. Not a new app from an empty folder. |
| **Graded labs** | Twelve labs. Each has a check that prints pass or fail. The checks are held out: they sit outside the directory Claude works in, like CI. |
| **Real runs** | The terminal scenes in the videos are cut from recorded Claude Code runs. The transcripts are in [`recordings/`](../../recordings/). |
| **Kept current** | Every 15 days the course's facts are checked against the documentation, and Lesson 15 is re-recorded. |

## The idea the course is built on

When a session goes wrong, it is almost always one of four things:

1. **Claude couldn't see something.** A decision from a meeting. A deploy step in someone's head. (Lessons 03, 04)
2. **Claude had no check to run.** It stopped when the work looked done. (Lessons 05, 06)
3. **A rule needed to be enforced, not requested.** (Lessons 07, 13)
4. **A default cost more than the task was worth.** (Lessons 08, 12)

These four come from Anthropic's own best-practices page for Claude Code.
The lessons turn each one into something you practise.

## What you can stop doing

If you learned Claude Code a while ago, some habits are now busywork:

- Writing IMPORTANT in capitals in `CLAUDE.md`
- Adding "think harder" or "be thorough" to prompts
- Treating the context window as your main worry
- Describing your file layout to Claude

Each was good advice once. Lesson 08 says what replaced them.

## Set up

```bash
git clone https://github.com/thejesh23/claude-code-for-engineers
cd claude-code-for-engineers
claude --version
uv run pytest -q practice
uv run tools/lab.py status
```

You should see a Claude Code version, 25 passing tests, and twelve labs
marked "not started". If `claude` is not found, install it from the official
quickstart, then come back.

Now do the [exercise](exercise.md).
