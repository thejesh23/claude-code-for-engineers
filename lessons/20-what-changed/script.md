# Video script: What changed: checked against Claude Code 2.1.332

Target length: about 1 minute.

## Scene 1: Title
visual: slide
layout: title
title: What changed
bullets:
- Checked against Claude Code 2.1.332, on 28 November 2026.

> This last lecture is replaced every fifteen days. It tells you which
> version of {Claude Code|Clawd Code} the course was checked against, and
> what changed.

## Scene 2: The check
visual: terminal
focus: 1-2 | 3-8
code:
```
$ claude --version
2.1.332 (Claude Code)
$ uv run tools/freshness.py
- Course last checked against Claude Code 2.1.332 on 2026-11-28
- Installed here: 2.1.332
- Releases since the last check: 0
- Facts checked: 57, changed: 0
Every fact still matches the documentation.
```

> This edition was checked against version two point one, point three three
> two.

> A script in the repository checks every fact in the course against the
> documentation page it came from. Fifty-seven facts. All of them hold. You
> can run it yourself.

## Scene 3: Then and now
visual: slide
title: If you learned this earlier
bullets:
- Sessions now start in auto mode
- claude -p denies what it would have asked
- Effort replaced "think harder"
- The context window is rarely the limit

> If you learned this tool a while ago, four things changed under you.
> Sessions now start in auto mode.

> A scripted run denies anything that would have asked.

> Effort replaced think harder.

> And the context window is rarely the limit any more.

## Scene 4: New this release
visual: slide
layout: cards
title: New in 2.1.332
bullets:
- Skills from MCP servers | A connected server can bring instructions, not only tools. Review it first.
- A new hook event | It can refuse a skill's shell commands as the skill loads.

> Two things in this release touch the course. Skills can now come from
> {MCP|M C P} servers. So a server can bring instructions, not only tools.
> Review a server before you connect it. That is lesson thirteen.

> And there is a new hook event, that can refuse a skill's shell commands as
> it loads. One more place to enforce a rule. Nothing in this release changes
> a lab.

## Scene 5: See you in fifteen days
visual: slide
layout: title
title: Next check: 13 December 2026
bullets:
- Found something out of date? Open an issue.

> The next check is due on the thirteenth of December. If you find something
> out of date before then, open an issue on the course repository. That is a
> real contribution.
