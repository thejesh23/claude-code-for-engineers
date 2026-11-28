# Lesson 11: Skills, subagents and MCP: when each earns its place

**Time:** 3 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 11`

Most courses start here: a tour of every extension point. This one arrives
late on purpose. You have now met the problems these features solve, so you
can tell when one earns its place.

## Add a feature when its trigger shows up

| When this happens | Add |
|---|---|
| Claude gets a command or convention wrong twice | A line in `CLAUDE.md` |
| A rule only matters in one directory | `.claude/rules/` with `paths:` |
| The team has a procedure with steps (a release, a runbook) | A **skill** |
| Something must happen every time, no exceptions | A **hook** or a deny rule |
| You want a reviewer that can't edit, or a worker with fewer tools | A **subagent** |
| What Claude needs lives in another system | A CLI it can run; if there is none, **MCP** |
| You want the same setup in several repositories | A **plugin** |

If none of these has happened yet, add nothing. Every extension costs
context, maintenance, or both.

## A skill: team knowledge, loaded when needed

`.claude/skills/release-notes/SKILL.md`:

```markdown
---
name: release-notes
description: Write the release notes entry for the next Ledgerly version from the commits since the last tag.
disable-model-invocation: true
---
1. Find the last tag with `git describe --tags --abbrev=0`. If there is none, stop and ask.
2. List the commits since that tag. Keep only changes a user of the command line would notice.
3. Write one line per change at the top of CHANGELOG.md, under a heading with the new version.
4. Show the entry and stop. Don't tag or push.
```

- A skill's body is loaded only when the skill runs, so a long procedure
  here does not weigh on unrelated work the way it would in `CLAUDE.md`. For
  an ordinary skill, Claude sees the name and description until then.
- `disable-model-invocation: true` means only you can start it, with
  `/release-notes`. Use it for anything with side effects. With that line,
  not even the description is in the context until you type the command.
- The `CLAUDE.md` rule applies: write down only what Claude can't find.

## A subagent: a worker with its own context and its own tools

`.claude/agents/reviewer.md`:

```markdown
---
name: reviewer
description: Reviews a diff against the request it was written for. Use after a change is made and before it is committed.
tools: Read, Grep, Glob
---
You are reviewing a change you didn't write. Compare the diff with the request you are given.
Report only what affects correctness, with the file and line. Skip style.
```

`tools: Read, Grep, Glob` is enforced by Claude Code. This reviewer cannot
edit what it reviews, however it is prompted. You saw it work in Lesson 06
([`recordings/lab11-reviewer.txt`](../../recordings/lab11-reviewer.txt)).

Subagents are good for parallel work, for keeping long output out of your
conversation, for fresh eyes, and for narrower tools. They cost tokens, and
they do not make the answer smarter.

## MCP, and when a CLI is enough

If the other system has a command-line tool, that is usually the easiest way
in. With `gh` installed and signed in, Claude opens pull requests and reads
review comments with no setup. For a tool it hasn't seen, pointing it at
`--help` is enough.

For systems without one, add an MCP server:

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

Connected servers add their tool names and instructions to every session.
Turn off the ones you are not using, under `/mcp`. Lab 18 connects a real
server and reads its code first.

## Trust

A plugin, a skill or an MCP server from someone else is code and
instructions running with your permissions. Read it before you install it,
the way you would read a dependency. Lesson 13 is about why.

Now the [exercise](exercise.md).
