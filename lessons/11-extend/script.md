# Video script: Skills, subagents and MCP: when each earns its place

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Skills, subagents and MCP
bullets:
- When each one earns its place.

> Most courses start with a tour of every feature. We left it until now, on
> purpose. You have met the problems. So you can tell when a feature is the
> answer.

## Scene 2: Triggers
visual: slide
title: Add a feature when its trigger shows up
bullets:
- Wrong twice about a command: a line in CLAUDE.md
- A team procedure with steps: a skill
- Must happen every time: a hook
- A reviewer that can't edit: a subagent
- Another system, with no CLI: MCP

> Each feature has a trigger. It gets a command wrong twice. Add a line to
> your instructions file.

> Your team has a procedure with steps. A release. A runbook. That is a
> skill.

> Something must happen every time. A hook.

> You want a reviewer that cannot edit. A subagent.

> And what it needs lives in another system, with no command line tool.
> That is {MCP|M C P}. If none of these has happened, add nothing.

## Scene 3: A skill
visual: code
lang: text
file: .claude/skills/release-notes/SKILL.md
focus: 1-3 | 4 | 6-9
notes:
- Claude sees only the name and description until it runs
- Only a person can start it: /release-notes
- The procedure. Things that are in nobody's code.
code:
```
---
name: release-notes
description: Write the release notes entry for the next version.
disable-model-invocation: true
---
1. Find the last tag. If there is none, stop and ask.
2. Keep only changes a user of the command line would notice.
3. Write one line per change at the top of CHANGELOG.md.
4. Show the entry and stop. Don't tag or push.
```

> A skill is a file. A name, and a description. That is all that is loaded
> until the skill runs. So a long procedure here costs nothing on an
> unrelated bug fix.

> This line means only a person can start it. A release has side effects.
> You type the command yourself.

> And then the steps. The things that are in nobody's code.

## Scene 4: A subagent
visual: code
lang: text
file: .claude/agents/reviewer.md
focus: 1-3 | 4 | 6-8
notes:
- Claude picks a subagent by its description
- Read and search. No Edit, no Write, no Bash. Enforced.
- Say what to leave out
code:
```
---
name: reviewer
description: Reviews a diff against the request it was written for.
tools: Read, Grep, Glob
---
You are reviewing a change you didn't write. Compare the diff
with the request. Report only what affects correctness, with
the file and line. Skip style.
```

> A subagent is a file too. A worker with its own context.

> And its own tools. This one can read and search. It cannot edit, or run
> commands. The harness enforces that. A reviewer that cannot change what it
> reviews.

> And its instructions say what to leave out. Skip style.

## Scene 5: Use them
visual: terminal
focus: 1 | 2-3
code:
```
> /release-notes
> have the reviewer check review/D.diff against
  review/D.task.md
```

> You use the skill by typing its name.

> And you ask for the reviewer in plain words. You saw one at work in lesson
> six. It found the weakened tests.

## Scene 6: Subagent costs
visual: slide
layout: cards
title: What a subagent buys
bullets:
- It buys | Parallel work. Long output kept out of your conversation. Fresh eyes. Fewer tools.
- It costs | Tokens, and sometimes time. It is the same model: not a smarter answer.

> Be clear about what a subagent buys. Parallel work. Noisy output kept out
> of your conversation. Fresh eyes. Fewer tools.

> And what it costs. Tokens. Sometimes time. And it is the same model. You
> get a second look. You do not get a smarter answer.

## Scene 7: MCP or CLI
visual: terminal
focus: 1-2 | 3 | 4
notes:
- If there is a CLI, that is usually enough
- For systems without one
- See what is connected. Turn off what you don't use.
code:
```
$ gh pr list
$ gh pr view 12 --comments
$ claude mcp add --transport http notion https://mcp.notion.com/mcp
> /mcp
```

> For other systems, check for a command line tool first. With the GitHub
> one installed, it reads pull requests and comments with no setup at all.

> Where there is no such tool, add an {MCP|M C P} server. One command.

> Every connected server adds to every session. So turn off the ones you are
> not using. And read anything you install from someone else. It runs with
> your permissions.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 11
bullets:
- One skill, started only by you
- One reviewer that cannot edit
- Then try to make it edit

> Your turn. Lab eleven. Write one skill, that only you can start.

> And one reviewer that cannot edit.

> Then ask it to edit something, and see what happens. Next. Letting it run
> without you.
