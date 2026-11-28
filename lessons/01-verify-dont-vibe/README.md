# Lesson 01: Verify, don't vibe: how this course works

**Time:** 3 minute video · 15 minute setup
**You'll need:** a terminal, git, [uv](https://docs.astral.sh/uv/) and Claude Code, on Windows, macOS or Linux

Claude Code can change a codebase faster than you can read the change. That
is the whole problem. Your name is on the commit, so the job is no longer
typing the code. The job is making sure the code is right.

This course is about that job. It is short, and almost all of it happens in
a terminal.

## What is different here

| | |
|---|---|
| **Existing code** | You work on Ledgerly, a small project with tests, a legacy corner and problems nobody has found. Not a new app from an empty folder. |
| **Graded labs** | Seventeen labs. Each has a check that prints pass or fail. The checks are held out: they sit outside the directory Claude works in, like CI. |
| **Real runs** | The terminal scenes in the videos are cut from recorded Claude Code runs. The transcripts are in [`recordings/`](../../recordings/). |
| **Kept current** | Every 15 days the course's facts are checked against the documentation, and Lesson 20 is re-recorded. |

## The idea the course is built on

When a session goes wrong, it is almost always one of four things:

1. **Claude couldn't see something.** A decision from a meeting. A deploy step in someone's head. (Lessons 03, 04)
2. **Claude had no check to run.** It stopped when the work looked done. (Lessons 05, 06)
3. **A rule needed to be enforced, not requested.** (Lessons 07, 13)
4. **A default cost more than the task was worth.** (Lessons 08, 12)

These four come from Anthropic's own best-practices page for Claude Code.
Lessons 02 to 13 turn each one into something you practise. Lessons 14 to 18
then use the method on the jobs you do every day: planning a feature,
debugging, checking a real program, merging parallel work, and connecting
tools and CI.

## What you can stop doing

If you learned Claude Code a while ago, some habits are now busywork:

- Writing IMPORTANT in capitals in `CLAUDE.md`
- Adding "think harder" or "be thorough" to prompts
- Treating the context window as your main worry
- Describing your file layout to Claude

Each was good advice once. Lessons 04 and 08 say what replaced them.

## Where Claude Code runs

The loop is the same everywhere. What changes is where the code runs and how
you see it.

| Where | Good for |
|---|---|
| **Terminal** (`claude`) | Everything in this course. Scripts, pipes, CI |
| **VS Code and JetBrains** | The same sessions with inline diffs, `@` mentions of open files, and plan review in the editor |
| **Desktop app** | Several sessions side by side, each in its own worktree, with a visual diff and app previews |
| **Cloud sessions** (claude.ai/code) | Work on a repository you don't have locally; start a task and review the pull request later |
| **Mobile** | Starting and steering tasks away from your desk |

The course uses the terminal because every step is visible and repeatable.
Use the surface you like for your own work. The lessons apply unchanged.

## On Windows

The course is tested on Windows as well as macOS and Linux: every lab check
runs on all three in CI. Two things to do first:

1. **Install Git for Windows.** It gives you git and **Git Bash**. Claude
   Code uses it for its shell tool, and the hooks in Lesson 07 are run with
   it.
2. **Type the course's commands in Git Bash**, not in PowerShell or CMD. The
   lessons use small shell commands (`cat`, `echo … |`, `patch`) that Git
   Bash has and PowerShell spells differently.

Everything else is the same. Where a lesson needs Python it says
`uv run python`, never `python3`, because that works on every system once uv
is installed. One feature is not available on native Windows: the sandbox in
Lesson 07's exercise needs macOS, Linux or WSL2.

## Set up

```bash
git clone https://github.com/thejesh23/claude-code-for-engineers
cd claude-code-for-engineers
claude --version
uv run pytest -q practice
uv run tools/lab.py status
```

You should see a Claude Code version, 25 passing tests, and seventeen labs
marked "not started". If `claude` is not found, install it from the official
quickstart, then come back.

Now do the [exercise](exercise.md).
