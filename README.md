# Claude Code for Engineers: Verify, Don't Vibe

A short, practical course on agentic coding for software engineers and
computer science students. Twenty lessons, seventeen graded labs, almost all of
it in a terminal.

Claude Code can change a codebase faster than you can read the change. This
course is about the part that is still your job: knowing the result is right.

**Last checked against Claude Code 2.1.332 on 2026-11-28.** The next check is
due 2026-12-13 ([how](publishing/UPDATE-PLAYBOOK.md)).

## Start

```bash
git clone https://github.com/thejesh23/claude-code-for-engineers
cd claude-code-for-engineers
uv run pytest -q practice        # 25 passed
uv run tools/lab.py status
```

Then [Lesson 01](lessons/01-verify-dont-vibe/). The full list is in
[CURRICULUM.md](CURRICULUM.md). When something doesn't behave as a lesson
shows, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

You need git, [uv](https://docs.astral.sh/uv/), and Claude Code with any
plan that lets you run it. It works on Windows, macOS and Linux, and CI runs
every lab check on Windows and Linux. On Windows, install Git for Windows and
use Git Bash. The practice project is Python; the ideas are not.

## How the labs work

```bash
uv run tools/lab.py start 05     # new branch, lab files added, brief at practice/ledgerly/LAB.md
cd practice/ledgerly && claude   # do the work with Claude Code
uv run tools/lab.py check 05     # from the repository root: pass, or what to look at
```

- The practice project is [Ledgerly](practice/ledgerly/), a small expense
  splitter with tests, a legacy corner and a few problems nobody has found.
- The checks live in [`labs/held-out/`](labs/held-out/), outside the
  directory Claude works in. They run cases the agent never saw, the way CI
  or a reviewer would. Reading them first only cheats you.
- Every check is proved in CI: it fails on the starting state and passes on a
  reference solution.

## What is in the videos

Terminal scenes are cut from [`recordings/`](recordings/): real Claude Code
runs on the labs, shortened and never reworded. Among them: a run where
Claude had to guess a team decision and guessed wrong, one where a hook
stopped an edit the user insisted on, one where an unattended run was refused
its test command, and one where a vendor file tried to give it orders.

## How this course is made

This course contains the use of artificial intelligence. The lessons and
video scripts were drafted with Claude Code and reviewed by the instructor.
The narration is a text-to-speech voice. Every lab check is tested, and every
version-sensitive claim is listed in [`course-facts.toml`](course-facts.toml)
with the documentation page it came from.

This is an independent course. It is not made, endorsed or sponsored by
Anthropic. "Claude" and "Claude Code" are Anthropic's trademarks.

## For maintainers

```bash
uv run pytest                               # labs, lessons, tools
uv run python tools/check_lessons.py        # every lesson has its four files and a valid script
uv run tools/freshness.py                   # facts against the live documentation
uv run tools/record_session.py NAME --cwd DIR "prompt" -- FLAGS   # record a real run
uv run python tools/render_video.py lessons/02-the-loop            # render one lecture
uv run python tools/udemy_package.py        # build dist/udemy/
```

MIT licensed.
