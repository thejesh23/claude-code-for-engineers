# Video script: Change a default, on purpose: modes, effort and cost

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Change a default, on purpose
bullets:
- The fourth reason: a default cost too much.

> A new session makes decisions for you. Mostly good ones. This lesson is
> about knowing what they are, so you can change one when it costs you.

## Scene 2: Four defaults
visual: slide
layout: steps
title: What a new session decides for you
bullets:
- It starts in auto mode
- It thinks at medium effort
- It delegates to subagents
- It compacts the conversation

> There are four. It starts in auto mode.

> It thinks at medium effort.

> It hands work to subagents when it sees a reason.

> And it compacts the conversation as it grows. Leave all four alone, until
> a task costs more than it should.

## Scene 3: Modes
visual: terminal
focus: 1-2 | 3-4 | 5-6
notes:
- Manual: you approve each edit and command
- Plan: explore, propose, change nothing until you approve
- For scripts: only what you allowed, deny the rest
code:
```
$ claude --permission-mode manual
  # sensitive work, unfamiliar code
$ claude --permission-mode plan
  # explore before changing anything
$ claude -p "run the test suite" --permission-mode dontAsk \
    --allowedTools "Bash(uv run pytest *)" "Read"
```

> You choose the mode when you start, or with shift tab inside a session.
> Manual. You approve every edit and command. Good for your first hour in
> code that handles money.

> Plan. It explores and proposes, and edits are blocked until you approve.

> And for scripts, {dontAsk|don't ask}. It may use only what you allowed, and
> everything else is denied. Nobody is there to answer a prompt.

## Scene 4: Auto mode
visual: slide
title: Auto mode: a second model checks each action
bullets:
- Stops: curl piped to a shell, production deploys, force pushes
- Stops: data sent out, actions driven by what it read
- It is a judgment, not a rule

> Auto mode sits in the middle. A second model checks each action before it
> runs. It stops the things you would want a person to stop. A download piped
> into a shell. A production deploy. A force push over someone's work.

> Sensitive data going out. And actions that seem to come from something it
> read, not from you.

> But it is a judgment. It can be wrong. So your never rules still go in a
> deny rule or a hook.

## Scene 5: Effort
visual: terminal
focus: 1 | 2 | 3 | 4-5
notes:
- A rename you are reviewing step by step
- The default. Everyday feature work.
- A flaky test. A bug in code you didn't write.
- One hard question, without changing the setting
code:
```
> /effort low
> /effort medium
> /effort high
> ultrathink: why does this test pass alone and fail in
  the full run?
```

> Effort is how long it thinks. Low, when you are going back and forth and
> reviewing every step.

> Medium is the default. It is plenty for scoped feature work.

> High, when being right depends on cases that are easy to miss. A flaky
> test. A bug in code you didn't write.

> And for one hard question in the middle of routine work, put ultra think
> in that prompt. Think harder, and be thorough, are just words now. Effort
> is the control.

## Scene 6: Cost
visual: terminal
focus: 1 | 2 | 3
notes:
- Where did the tokens go? By skill, subagent, plugin
- Between unrelated tasks. It costs nothing.
- What is loaded before you type anything
code:
```
> /usage
> /clear
> /context
```

> Three commands for cost. Usage shows where the tokens went.

> Clear starts a fresh conversation. Every request sends the whole
> conversation again. So three unrelated tasks in one session means the
> fourth pays for all three. Clear between tasks. It costs nothing.

> And context shows what is loaded before you type a word. You will rarely
> run out of room these days. You can still pay for room you don't need.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 08
bullets:
- Ten situations
- Pick the mode, the effort, or the move
- Unsure? Ask where the docs say so

> Your turn. Lab eight has ten situations. Pick the mode, the effort, or the
> move for each.

> If you are unsure, ask where the documentation says so, and read the page.

> Next, part three. Steering a session while it runs.
