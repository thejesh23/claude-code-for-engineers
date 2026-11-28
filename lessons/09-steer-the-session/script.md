# Video script: Steer the session: Esc, rewind, and a refactor that changes nothing

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Steer the session
bullets:
- Watch the first minute. Step in early.

> Nothing you configure replaces watching the first minute, and stepping in
> when it heads the wrong way. There are only a few controls. Learn them by
> heart.

## Scene 2: The controls
visual: terminal
focus: 1 | 2 | 3 | 4 | 5-6
notes:
- Stop now. Keep what is done. Redirect.
- Roll back code, conversation, or both
- Start over with an empty context
- A side question that stays out of the history
- Name a session. Come back tomorrow.
code:
```
Esc
> /rewind
> /clear
> /btw what does --top do when it is larger than the list?
> /rename report-refactor
$ claude --resume report-refactor
```

> {Esc|Escape} stops it, right now, and keeps everything it has done. Then
> you redirect.

> Rewind rolls back. The code, the conversation, or both, to an earlier
> prompt. So you can try the bold approach first, and undo it if it fails.

> Clear starts over, with an empty context.

> By the way asks a side question, and leaves it out of the history.

> And rename gives the session a name, so you can resume it another day.

## Scene 3: Two corrections
visual: slide
layout: steps
title: After two failed corrections, start fresh
bullets:
- First correction: fine
- Second correction, still wrong: stop
- /clear, and one better prompt

> Here is a rule of thumb. You correct it once. Fine.

> You correct the same thing again, and it is still wrong. Stop there.

> A third correction just adds to a conversation that already holds two
> failed attempts. Clear, and write one better prompt, with what you learned.

## Scene 4: Not git
visual: slide
layout: cards
title: Checkpoints are not git
bullets:
- Checkpoints | Cover files Claude edited with its own tools. Not files a shell command changed.
- Git | Covers everything. Commit before a risky step. One branch per task.

> Rewind uses checkpoints. They cover files {Claude|Clawd} edited with its
> own tools. A file that only a shell command touched is not restored.

> So git is still your safety net. Commit before a risky step. One branch
> per task.

## Scene 5: Pin the behaviour
visual: terminal
file: recordings/lab09-refactor.txt
focus: 1-2 | 3-4 | 5-6
code:
```
> Read LAB.md and do it, in the order it gives. … Commit the
  characterization tests before you refactor. …
⏺ Generated 66 golden cases with no exceptions. …
⏺ The golden tests pass against the unchanged code (91 passed).
  They pin the quirks too, such as the missing space at width 16. …
⏺ Bash(git add tests/test_report_golden.py && git commit -q -m "Add golden …
```

> The real test of steering is a refactor. Change the structure, change
> nothing else. This is a recorded run of lab nine. The report function is
> ugly, and two finance teams depend on its exact output.

> First, pin the behaviour. Sixty-six cases, recording what it prints today.
> Quirks included. And they pass before anything changes.

> Then commit. That commit is the way back.

## Scene 6: Small steps
visual: terminal
file: recordings/lab09-refactor.txt
focus: 1-3 | 4-6 | 7
code:
```
⏺ Now the refactor, in small steps. Step 1 pulls out the padded-row
  helper that's repeated everywhere. …
⏺ Bash(uv run pytest -q 2>&1 | tail -1) …
⏺ Step 2 extracts the expenses section. …
⏺ Bash(uv run pytest -q 2>&1 | tail -1) …
⏺ Step 2 passes. Step 3 extracts the balances and settle-up sections …
  4. **The golden tests were not edited** during the refactor.
```

> Then small steps. Pull out one helper. Run the tests.

> The next section. Run the tests. And the next.

> And this line matters most. The golden tests were not edited. If a test
> needs updating during a refactor, that is the behaviour changing.

## Scene 7: The check
visual: terminal
focus: 1-4 | 5-8
code:
```
$ uv run tools/lab.py check 09
✔ tests/test_report_golden.py exists
✔ The project's own tests pass, yours included
✔ Your golden tests notice when the output changes
✔ The report is identical to the original for 1,488 inputs
✔ render() takes the same arguments
✔ Every function is short, with few branches
Lab 09: PASS (6/6)
```

> The check doesn't trust your tests. First it changes one word of the
> report, and makes sure your tests notice. Then it compares the new function
> with the original, on nearly fifteen hundred inputs you never saw.

> Identical. Same arguments. And every function short.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 09
bullets:
- Pin, commit, small steps
- Use Esc and /rewind on purpose
- The tests don't change

> Your turn. Lab nine. Pin, commit, small steps.

> Use {Esc|escape} and rewind on purpose, at least once each, so they are in
> your hands when you need them.

> And the tests don't change. Next, turning a change into a pull request.
