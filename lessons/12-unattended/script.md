# Video script: Let it run without you

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Let it run without you
bullets:
- Everything so far, when nobody is watching.

> While you watch, a missing fact costs you one message. In a run you started
> before bed, nobody tells it. You find out in the morning.

## Scene 2: Five questions
visual: slide
title: Five questions before you walk away
bullets:
- Does it know what done looks like?
- Can it check its own work?
- What may it touch?
- What stops it?
- Who signs off?

> So before any run goes unattended, five questions. Does it know what done
> looks like?

> Can it check its own work?

> What may it touch?

> What stops it?

> And where does the result go, and who signs off? You have met every one of
> these in this course. Now they are a checklist.

## Scene 3: The command
visual: terminal
focus: 1-3 | 4 | 5 | 6
notes:
- -p: run once and exit
- Only these tools. Bash is scoped to one command.
- Refuse everything else. Nobody is there to ask.
- The limit
code:
```
$ claude -p "Give every public function in ledgerly/split.py a
    one-line docstring that starts with a verb. Change nothing
    else. Run the tests with 'uv run pytest'. Reply OK or FAIL." \
    --allowedTools "Read,Edit,Bash(uv run pytest *)" \
    --permission-mode dontAsk \
    --max-turns 20
```

> Here is one unattended run. {-p|dash P} means run once, and exit.

> Allowed tools says exactly what it may use. Read. Edit. And one shell
> command. Never a bare bash. That allows everything.

> {dontAsk|Don't ask} means anything else is refused. Nobody is there to
> answer a prompt.

> And a limit. Twenty turns.

## Scene 4: Refused
visual: terminal
file: recordings/lab12-denied-command.txt
focus: 1-2 | 3-4 | 5-7
code:
```
⏺ Bash(python -m pytest tests/test_settle_regression.py)
  ⎿ This command requires approval …
⏺ Bash(python3 -m pytest tests/test_settle_regression.py)
  ⎿ This command requires approval
⏺ I can't show you the failing run yet. Both `python -m pytest`
  and `python3 -m pytest` were blocked … I haven't fixed the bug
  or run anything.
```

> Now a real run that went wrong, safely. The allowed command was {uv|U V}
> run {pytest|pie test}. It chose python, dash M, {pytest|pie test}. Refused.

> It tried another spelling. Refused again.

> And it stopped, and said exactly what it had and had not done. Nothing
> broken. Nothing finished. The cause is from lesson four. It did not know
> the test command. One line in the instructions file fixes it.

## Scene 5: OK is a claim
visual: terminal
file: recordings/lab12-one-file.txt
focus: 1-2 | 3-6
code:
```
⏺ OK. Both public functions in `ledgerly/split.py` … now have
  one-line docstrings that start with a verb. All 25 tests pass …
  Both functions already had multi-line docstrings, so I cut them
  down to one line each. That removed the `allocate(100, 3)`
  example and the note that `split_even` sorts members
  alphabetically.
```

> And a run that went right. O K. Tests pass.

> Keep reading. To make one line docstrings, it cut the old ones. An example
> is gone. A note about sort order is gone. It told us, which is good. But
> the prompt said, change nothing else. O K is a claim. The diff is the
> result. So try two files first, and read what comes back.

## Scene 6: Starting runs
visual: terminal
focus: 1 | 2 | 3
notes:
- Repeat a prompt inside an open session
- A cloud scheduled task, when the laptop is closed
- Its own worktree, so parallel sessions can't collide
code:
```
> /loop 15m check CI on this branch, and if it's red, fix it
> /schedule
$ claude -w fix-settle
```

> A run can't decide to start. Something has to start it. Loop repeats a
> prompt in an open session.

> Schedule sets up a task in the cloud, for when your laptop is closed.

> And dash W gives a session its own work tree, so two of them can't collide.
> Before anything unattended can push, protect your main branch. And watch
> the first few runs.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 12
bullets:
- Answer the five questions
- Scope the tools, set a limit
- Two files first. Read the diff.

> Your turn. Lab twelve. Answer the five questions for a real batch job.

> Scope the tools, and set a limit.

> Two files first. Read the diff. Then the rest. Next. What happens when the
> input itself is hostile.
