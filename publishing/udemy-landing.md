# Udemy course landing page

Edit this file, then run `uv run python tools/udemy_package.py`. The tool
checks Udemy's limits (title at most 60 characters, subtitle at most 120, a
description of at least 200 words, at least 4 learning objectives) and copies
everything into `dist/udemy/UPLOAD.md`.

Rules learned the hard way (see UPDATE-PLAYBOOK.md): the first line of the
description is Udemy's AI disclosure sentence, word for word; no links
anywhere on the landing page; time claims match the real video length.
Udemy's link filter also rejects file names that look like domains, so
nothing here may say `CLAUDE.md` (it reads `.md` as a web address).

## Title

Claude Code for Engineers: Verify, Don't Vibe

## Subtitle

Agentic coding on real code: graded labs on checks, diff review, hooks, permissions and prompt injection

## Description

This course contains the use of artificial intelligence.

Claude Code can change a codebase faster than you can read the change. Your name is still on the commit. This course is about the part of agentic coding that is still your job: knowing the result is right.

It is short and practical. About 43 minutes of video, almost all of it in a terminal, and about nine hours of hands-on labs. You don't build a new app from an empty folder. You work on an existing project with tests, legacy code and problems nobody has found, because that is what most engineering work is.

There are seventeen graded labs. Each one has a check that prints pass or not yet, and the checks are held out: they run cases the agent never saw, the way CI or a reviewer would. A fix written only to satisfy the visible test fails. A regression test that doesn't fail on the old code fails. A refactor that changes one character of output, on any of 1,488 inputs, fails.

What you see in the videos is real. The terminal scenes are cut from recorded Claude Code sessions, and every transcript is in the course repository. You will see a run where Claude had to guess a team decision and guessed wrong, a run where a hook stopped an edit the user insisted on, an unattended run that was refused its test command, and a vendor file with hidden instructions for AI agents.

The course follows the four reasons a session goes wrong: Claude couldn't see something, it had no check to run, a rule was requested when it needed to be enforced, or a default cost more than the task was worth. Features such as skills, subagents, hooks and MCP appear when the problem they solve has shown up in a lab, not as a tour.

Then you use the method on everyday jobs: turning a two-sentence request into a spec and a step-by-step build, finding the cause of a test that passes alone and fails in the suite, checking a command by running it when its unit tests already pass, merging two branches that rewrote the same function, and connecting a real MCP server and a GitHub Actions workflow.

The course is kept current. Every 15 days its facts are checked against the Claude Code documentation by a script in the repository, and the last lecture, What changed, is replaced. The lecture title says which version it was checked against. If you learned Claude Code a while ago, that lecture also lists the habits you can drop.

All lessons, labs, checks and recordings are in a free, open source GitHub repository: thejesh23/claude-code-for-engineers. Every lecture links to its written lesson there.

You need Claude Code and a plan that lets you run it. The labs use Python and the uv tool, and the ideas apply in any language.

How this course is made: the lessons and video scripts were drafted with Claude Code and reviewed by the instructor, and the narration uses a text-to-speech voice. This is an independent course. It is not made, endorsed or sponsored by Anthropic.

## What you'll learn

- Follow Claude Code's loop and tell what the model decided from what the harness enforced
- Ask questions about unfamiliar code so the answers can be checked in seconds
- Give Claude what it can't see, and keep a short project instructions file that earns every line
- Turn "fix this" into a failing test, a fix and evidence you can read
- Spot the five ways an agent's change is wrong while its tests pass
- Enforce rules with deny rules and hooks, and know where their edges are
- Choose permission modes and effort levels on purpose, and see what costs tokens
- Steer a session with Esc, rewind and clear, and refactor without changing behaviour
- Write pull requests maintainers can review quickly, with honest AI disclosure
- Add a skill, a subagent or MCP only when its trigger shows up
- Plan a feature from a short request: interview, spec, small reviewable steps
- Debug failures by finding the cause before any fix, including order-dependent tests
- Verify real program output, not only unit tests
- Run parallel sessions in worktrees and resolve merge conflicts without losing work
- Connect MCP servers and GitHub Actions, and review them like code
- Run Claude Code unattended with scoped tools, a limit and a human sign-off
- Recognise prompt injection and layer defences so that no single one has to hold

## Requirements

- A computer running Windows, macOS or Linux (on Windows, Git for Windows, for Git Bash)
- You can read and write code in at least one language, and use git and a terminal
- Claude Code installed, with a plan or API key that lets you run it
- The uv tool for the labs, which installs Python for you (Lesson 01 shows the setup)
- No earlier experience with Claude Code or other coding agents

## Who this course is for

- Software engineers who use, or are about to use, Claude Code on real codebases
- Computer science students who want to learn agentic coding with engineering discipline
- Developers who learned Claude Code a while ago and want current practice
- Tech leads deciding what guardrails a team needs before it lets agents run
- Anyone building software with coding agents who has been burned by "all tests pass"
