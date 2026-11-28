# Video script: Tell Claude what it can't see

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Tell Claude what it can't see
bullets:
- The first reason a session goes wrong.

> {Claude|Clawd} starts every task by reading your code. And it reads well.
> So most of what you want to explain, it already knows. What it cannot find
> is what was never in the repository.

## Scene 2: The task
visual: code
lang: text
file: docs/specs/weighted-split.md
focus: 1 | 3-4 | 5-6
notes:
- The function to write
- Clear enough
- Adds up exactly. But who takes the leftover cent?
code:
```
split_weighted(total, weights, payer) -> dict[str, int]

- `weights` maps each member to their number of shares.
- `payer` is the member who paid.
- The result maps each member to what they owe.
  The shares add up to `total` exactly.
```

> Here is a task. Add weighted splits. One person takes the big room, and
> pays two shares.

> The specification says what the weights are, and who the payer is.

> And it says the shares add up exactly. But ten dollars split three ways
> leaves a cent over. Who takes it? The spec doesn't say. The team decided
> that in a meeting. The payer takes it.

## Scene 3: Run one
visual: terminal
file: recordings/lab04-without-decisions.txt
focus: 1-2 | 3-6 | 7-8
code:
```
> Implement split_weighted as described in
  docs/specs/weighted-split.md and make the tests pass. …
⏺ Bash(cat >> ledgerly/split.py <<'EOF' …
    Each member first gets the whole units their weight earns;
    leftover units go to the largest fractional remainders, ties
    broken alphabetically. …
  ⎿ 27 passed in 0.03s
⏺ I added `split_weighted` … `uv run pytest` passes with all 27 tests.
```

> Run one. A recorded session. Implement it from the spec, and make the tests
> pass.

> It had to choose a rule. It chose the largest remainder method. A sensible
> default. Clean code.

> Twenty-seven tests pass. It looks done.

## Scene 4: The check
visual: terminal
focus: 1-2 | 3-7
code:
```
$ uv run tools/lab.py check 04
✔ The project's own tests pass
✘ Held-out cases pass (the two decisions from the meeting)
    E         Differing items:
    E         {'asha': 334} != {'asha': 333}
    E         {'chen': 333} != {'chen': 334}
Lab 04: not yet (1/3)
```

> Run the check. The project's own tests pass.

> The held-out cases fail. Asha got the extra cent. It should have gone to
> Chen, who paid. Nobody told it. This was not a model failure. No amount of
> intelligence finds a fact that is not there.

## Scene 5: It said so
visual: terminal
file: recordings/lab04-without-decisions.txt
code:
```
⏺ `LAB.md` says the team made two decisions in a meeting that the
  spec leaves out, and I can't see them. … The rounding rule and
  the `payer` handling are the likeliest places for those decisions
  to matter. If you pass them on, I can adjust.
```

> And look at the end of its report. It told us. There are decisions I can't
> see. The rounding rule is the likeliest place. Read the whole report, not
> just the first line.

## Scene 6: Run two
visual: terminal
file: recordings/lab04-with-decisions.txt
code:
```
> Implement split_weighted as described in … and make the tests
  pass. Two decisions from our team meeting are not written down
  anywhere: every share rounds down and the payer takes the
  leftover units; and weights must be positive whole numbers,
  anything else is a ValueError. Then write CLAUDE.md …
```

> Run two. Same model. Same spec. Two more sentences in the prompt. The
> decisions from the meeting.

## Scene 7: The check, again
visual: terminal
focus: 1 | 2-5
code:
```
$ uv run tools/lab.py check 04
✔ The project's own tests pass
✔ Held-out cases pass (the two decisions from the meeting)
…
Lab 04: PASS (7/7)
```

> Run the check on that second run.

> It passes. That is the whole lesson. Tell it what it can't see.

## Scene 8: CLAUDE.md
visual: code
lang: text
file: CLAUDE.md (as written in that run; … marks a cut)
focus: 1-2 | 4-9 | all
notes:
- The single most useful line: how to run the check
- What is not in the code
- Fourteen lines in all. No file layout. No capitals.
code:
```
## Tests
- Run all tests with `uv run pytest` (use `uv run`, not bare `pytest`).
…
## Team decisions (not in the specs)
- `split_weighted` (spec: `docs/specs/weighted-split.md`):
  - Every share rounds down; the payer takes the leftover units on
    top of their own share. …
  - Weights must be positive whole numbers. Zero, negatives, floats,
    bools and strings raise `ValueError`.
- Money is always integer minor units; never use floats.
```

> The next session won't know those decisions either. So they go in a file
> that is loaded every time. {CLAUDE.md|Clawd dot M D}. This one was written
> in that same run. First, the test command. That is the most useful line in
> most of these files.

> Then the decisions that are not in the code.

> And that is all. Every line here is read on every task. So leave out what
> it can find by reading. No file layout. No capitals. If a rule has no
> exceptions, it does not belong here. It belongs in a hook. That is lesson
> seven.

## Scene 9: Your turn
visual: slide
title: Your turn: Lab 04
bullets:
- Let it guess, and run the check
- Give it the two decisions
- Write a CLAUDE.md under 30 lines

> Your turn. In lab four, let it guess first, and run the check.

> Then give it the two decisions. They are in the exercise page.

> Then write a short {CLAUDE.md|Clawd dot M D}. The check reads it too.
> Next, the second reason. No check to run.
