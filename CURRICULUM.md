# Curriculum

**Goal:** an engineer who can hand real work to Claude Code and know, not
hope, that the result is right.

## What you can do when you finish

Every item is taught in a lesson and practised in a graded lab.

- [ ] Follow a session's loop and tell the model's choices from the harness's rules (02)
- [ ] Get answers about unfamiliar code that you can check in seconds (03)
- [ ] Give Claude what it can't see, and keep a short `CLAUDE.md` that earns every line (04)
- [ ] Turn "fix this" into a failing test, a fix and evidence (05)
- [ ] Spot the five ways a change is wrong while its tests pass (06)
- [ ] Enforce rules with deny rules and hooks, and know their edges (07)
- [ ] Choose a permission mode and an effort level on purpose, and see what costs tokens (08)
- [ ] Stop, rewind and restart a session; refactor without changing behaviour (09)
- [ ] Ship a change as a pull request that a maintainer can review quickly (10)
- [ ] Add a skill, a subagent or MCP only when its trigger shows up (11)
- [ ] Run Claude unattended with scoped tools, a limit and a human sign-off (12)
- [ ] Recognise a prompt injection and layer defences so no single one has to hold (13)
- [ ] Turn a two-sentence request into a spec and a build you can review step by step (14)
- [ ] Find the cause of a failure before anything is changed (15)
- [ ] Check a program by running it, against something to compare with (16)
- [ ] Run sessions in parallel and merge their work without losing either side (17)
- [ ] Connect an MCP server and a CI workflow, and review both like code (18)
- [ ] Do all of it on your own code (19)

Every lesson has the same four parts:

| File | What it is |
|---|---|
| `README.md` | The written lesson. Complete without the video. |
| `script.md` | The video script: scenes, terminal content, narration. Rendered by `tools/render_video.py`. |
| `exercise.md` | The hands-on task. Lessons 02 to 18 each have a graded lab. |
| `quiz.md` | 3 to 5 questions with hidden answers. |

Lectures are short (1 to 3 minutes) and mostly terminal. The time goes into
the labs: about nine hours in all.

## Part 1: The loop

| # | Lesson | Lab |
|---|---|---|
| 01 | [Verify, don't vibe: how this course works](lessons/01-verify-dont-vibe/) | Set up |
| 02 | [The loop: your first fix in code you didn't write](lessons/02-the-loop/) | 02: fix a reported bug; held-out cases catch a fix written for one example |
| 03 | [Reading unfamiliar code: answers you can check](lessons/03-reading-code/) | 03: six questions; two obvious answers are wrong |

## Part 2: Four reasons a session goes wrong

| # | Lesson | Lab |
|---|---|---|
| 04 | [Tell Claude what it can't see](lessons/04-what-claude-cant-see/) | 04: a spec that leaves out two team decisions; write a `CLAUDE.md` under 30 lines |
| 05 | [Give Claude a check to run](lessons/05-give-it-a-check/) | 05: your regression test must fail on the old code |
| 06 | [Read the diff like a reviewer](lessons/06-read-the-diff/) | 06: six agent diffs to accept or reject |
| 07 | [Rules that can't have exceptions: deny rules and hooks](lessons/07-hard-rules/) | 07: a deny rule and two hooks; the check runs your hook |
| 08 | [Change a default, on purpose: modes, effort and cost](lessons/08-defaults/) | 08: ten situations, pick the setting |

## Part 3: Work like an engineer

| # | Lesson | Lab |
|---|---|---|
| 09 | [Steer the session: Esc, rewind, and a refactor that changes nothing](lessons/09-steer-the-session/) | 09: refactor a legacy function; output compared on 1,488 inputs |
| 10 | [From a change to a pull request](lessons/10-change-to-pr/) | 10: a description every sentence of which can be checked |
| 11 | [Skills, subagents and MCP: when each earns its place](lessons/11-extend/) | 11: one skill, one read-only reviewer |

## Part 4: Autonomy and safety

| # | Lesson | Lab |
|---|---|---|
| 12 | [Let it run without you](lessons/12-unattended/) | 12: a batch run with scoped tools and a limit |
| 13 | [Untrusted input: prompt injection, in practice](lessons/13-untrusted-input/) | 13: a vendor file with hidden instructions |

## Part 5: The method, on everyday jobs

| # | Lesson | Lab |
|---|---|---|
| 14 | [Plan a feature before you build it](lessons/14-plan-a-feature/) | 14: a two-sentence request; a spec, then a build in steps |
| 15 | [Debug what you don't understand](lessons/15-debug/) | 15: a test that passes alone and fails in the suite; cause before fix |
| 16 | [Verify what the tests can't see](lessons/16-verify-the-real-thing/) | 16: the unit tests pass and the command prints the wrong thing |
| 17 | [Parallel work, and the merge afterwards](lessons/17-parallel-work/) | 17: two branches that rewrote one function |
| 18 | [Connect a tool, and put Claude in CI](lessons/18-tools-and-ci/) | 18: a real MCP server and a GitHub Actions workflow |

## Part 6: Your own code, and staying current

| # | Lesson | Lab |
|---|---|---|
| 19 | [Capstone: a real change in a repository you care about](lessons/19-capstone/) | A checklist; you are the check |
| 20 | [What changed: checked against Claude Code 2.1.332](lessons/20-what-changed/) | Replaced every 15 days |

## Principles

1. **Terminal first.** A scene is a command and its output unless a picture
   explains something a terminal can't.
2. **Nothing invented.** Claude's output in a lesson comes from a file in
   `recordings/`. Shortened, never reworded.
3. **Problems before features.** A feature appears when the problem it
   solves has been felt in a lab.
4. **Held-out checks.** A lab passes when a check the agent never saw says
   so.
5. **Dated.** Every version-sensitive claim is in `course-facts.toml` with
   its source, and is re-checked every 15 days.
6. **Honest about how it is made.** Scripts are drafted with AI and reviewed
   by the instructor; narration is synthetic; the course says so.
