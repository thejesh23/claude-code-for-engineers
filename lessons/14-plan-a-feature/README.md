# Lesson 14: Plan a feature before you build it

**Time:** 3 minute video · 45 minute lab
**Lab:** `uv run tools/lab.py start 14`

Part 5 uses the method from Lessons 02 to 13 on the jobs you do every day.
The first is the most common one: someone asks for a feature in two
sentences.

A bug comes with a definition of done: the wrong thing stops happening. A
feature does not. Most of what "done" means is in someone's head, which is
the first cause from Lesson 04 at full size. So for a feature, the work
before the code matters more than the code.

## 1. Explore without changing anything

Plan mode lets Claude read, search and run commands to explore, and blocks
edits to your source until you approve a plan.

```bash
claude --permission-mode plan      # or Shift+Tab in a session, or /plan before one prompt
```

When the plan is ready you choose: approve and continue in auto mode,
approve and review each edit, or keep planning. Approving exits plan mode.

## 2. Get interviewed

You don't have to think of everything first. Ask to be asked:

```text
I want to give one member a statement of what they owe and why. I haven't
thought it through. Interview me until you could write the spec.
```

Claude asks about what you left open: what happens for a name that isn't in
the ledger, what the output looks like, what is out of scope. Each answer is
a decision that would otherwise be a guess.

## 3. Write it down, and read it

Plan mode blocks edits, so leave it first (`Shift+Tab`), then:

```text
write SPEC.md and stop, no code yet: goal, behaviour, out of scope, done when, and numbered steps
small enough to review one at a time
```

Then read it before you approve it. This is the cheapest review in the whole
task: changing a sentence costs seconds. Look for:

- **Out of scope.** It is what stops a feature growing. If it is empty, the
  feature has no edge.
- **Done when.** Something a test could check, not "works well".
- **Steps.** Each one small enough that you can read its diff.

The spec is also what you will point a reviewer at (Lesson 06) and what a
fresh session builds from.

## 4. Build one step at a time

```text
build SPEC.md one step at a time, in order. run uv run pytest after each
step and tell me what passed before you start the next
```

Commit after each step that passes. A feature that arrives as five small
commits can be reviewed. One that arrives as a single 600-line diff gets
skimmed.

If the build is long, start a fresh session for it. The spec carries
everything the build needs, and the planning conversation doesn't ride along.

## What the recordings show

- [`lab14-plan-mode.txt`](../../recordings/lab14-plan-mode.txt): plan mode on
  this lab. It explores and proposes, and edits nothing.
- [`lab14-write-the-spec.txt`](../../recordings/lab14-write-the-spec.txt):
  the product owner's answers go in, `SPEC.md` comes out, no code.
- [`lab14-build-from-the-spec.txt`](../../recordings/lab14-build-from-the-spec.txt):
  step 1, built from the spec alone, then a stop for review.
- [`lab14-finish-the-build.txt`](../../recordings/lab14-finish-the-build.txt):
  the remaining steps. The lab check passes.

Now the [exercise](exercise.md).
