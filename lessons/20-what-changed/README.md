# Lesson 20: What changed: checked against Claude Code 2.1.332

**Time:** 1 minute video
**Checked on:** 2026-11-28 · **Next check due:** 2026-12-13

This lesson is replaced every 15 days. It says which version of Claude Code
the course was last checked against, what changed in the tool since the
previous check that matters for these lessons, and what in the course
changed because of it.

## This edition

- **Version checked:** 2.1.332 (released 2026-11-25).
- **Facts checked:** 57 claims in [`course-facts.toml`](../../course-facts.toml),
  each against the documentation page it came from. All 57 hold.
- **Recordings:** all 22 in [`recordings/`](../../recordings/) were made
  with 2.1.332 on 2026-11-27 and 2026-11-28.

## What to know if you learned Claude Code earlier

These are the changes that most often make older tutorials wrong:

| Then | Now |
|---|---|
| Sessions asked before every edit and command | Interactive terminal and VS Code sessions start in **auto mode** (since v2.1.283). A classifier checks actions instead of you |
| `claude -p` could prompt | With no mode set, `claude -p` starts in Manual mode and **denies** what would have asked (since v2.1.302). Pre-approve with `--allowedTools` |
| "think hard", "think harder" raised the thinking budget | **Effort** is the control (`/effort`). Those phrases are ordinary text. `ultrathink` still works for one prompt |
| Manage the context window constantly | Most current models have a 1M-token window and compact on their own. `/clear` between tasks is still worth it, for focus and cost |
| Shout in `CLAUDE.md` | A plain sentence is followed. Rules with no exceptions go in hooks and deny rules |
| "routines" | Now called **cloud scheduled tasks** (`/schedule`) |

## New in 2.1.332 that touches the course

- **Skills from MCP servers (beta).** They show as `server:skill` in the `/`
  menu. Relevant to Lessons 11, 13 and 18: a connected server can now
  bring instructions as well as tools. Review a server before you connect it.
- **A `PreSkillShellCommand` hook event** can refuse a skill's inline shell
  commands as it loads. One more place to enforce a rule (Lesson 07).
- `/permissions` now refuses a rule that would be skipped at the next start
  and says why, which makes Lab 07 mistakes easier to spot.

Nothing in this release changes a lab.

## How this lesson is made

`uv run tools/freshness.py` fetches the documentation and the changelog,
checks every fact, and lists the lessons to touch. A person reads the
changelog entries, updates the lessons and this page, re-records what
changed, and re-renders the videos. The steps are in
[`publishing/UPDATE-PLAYBOOK.md`](../../publishing/UPDATE-PLAYBOOK.md).

The full changelog is in the Claude Code documentation. Run
`claude --version` to see what you have.
