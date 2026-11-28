# Lesson 04: Tell Claude what it can't see

**Time:** 3 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 04`

Claude starts every task by reading your code, and it reads well. It finds
your layout, your conventions and your test framework faster than you could
describe them. So most of what you are tempted to write down for it, it
already knows.

What it cannot find is what was never in the repository:

- a decision your team made in a meeting;
- a deploy step that lives in one person's head;
- which of two reasonable approaches you want.

## The same task, twice

Both runs are in [`recordings/`](../../recordings/). The task: implement
`split_weighted` from a spec. The spec does not say who takes the leftover
cent. The team decided that in a meeting: the payer does.

**Without the decision** (`lab04-without-decisions.txt`). Claude had to
choose. It chose the largest-remainder method, a sensible default, and wrote
clean code. The visible tests pass. The held-out check fails: `asha` gets the
cent that should go to `chen`. Claude even said so:

> The rounding rule and the `payer` handling are the likeliest places for
> those decisions to matter. If you pass them on, I can adjust.

**With the decision in the prompt** (`lab04-with-decisions.txt`). Same
model, same spec, two more sentences. The check passes.

The first run was not a model failure. No amount of intelligence finds a
fact that is not there.

## Where to put what Claude can't see

| It matters for | Put it in |
|---|---|
| This task | The prompt. Name the file, the symptom, and what "fixed" looks like. Include files with `@path`, paste the error. |
| Every session in this repo | `CLAUDE.md`. It is loaded every time. |
| One part of the codebase | `.claude/rules/name.md` with a `paths:` filter, so it loads only there. |
| Only you | `CLAUDE.local.md`, kept out of git. |
| A procedure with steps | A skill (Lesson 11). |

When you don't know what you want yet, ask to be interviewed:

```text
I want to add weighted splits but haven't thought it through.
Interview me until you could write the spec, then write it to SPEC.md.
```

## Keep CLAUDE.md short

Every line is read on every task, relevant or not. A good test before adding
a line: could Claude find this by reading the code, and would it go and look?
If both are yes, leave it out.

What belongs:

- how to confirm work here: the exact test, lint and typecheck commands;
- places where the code is misleading;
- decisions that are not in the repository;
- anything you have had to correct twice.

What does not: your file layout, your architecture, and words in capitals.
If Claude keeps missing a line, the file is too long, or the line is a rule
with no exceptions, and those belong in a hook (Lesson 07).

`/init` drafts the file. `/doctor` suggests cuts. The memory guide recommends
staying under 200 lines; the lab asks for under 30.

## In a large codebase or a monorepo

One `CLAUDE.md` at the root cannot hold what forty packages need, and should
not try.

- Put a `CLAUDE.md` in a package's own directory. It loads when Claude works
  on files there, not before.
- Use `.claude/rules/` with `paths:` for rules that follow a file type or a
  directory.
- Start `claude` in the package you are working on, not at the root, when the
  task is local to it.
- In a typed language, a code intelligence plugin lets Claude jump to a
  definition instead of reading ten files to find it.
- Say where to look. "The retry logic is in `services/billing/`" saves a
  search across the whole tree.

A real consequence of leaving out the test command: in two of this course's
recorded runs Claude ran `python -m pytest` in a project that uses
`uv run pytest`. One line in `CLAUDE.md` removes that guess.

Now the [exercise](exercise.md).
