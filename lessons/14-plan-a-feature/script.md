# Video script: Plan a feature before you build it

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Plan a feature before you build it
bullets:
- Part five: the method, on everyday jobs.

> Part five. You have the method. Now we use it on the jobs you do every
> day. The first one is the most common. Someone asks for a feature, in two
> sentences.

## Scene 2: The request
visual: code
lang: text
file: LAB.md
code:
```
The request, from product, in full:

> People keep asking what they personally owe and why. Can we
> give one member a statement?
```

> Here it is. Can we give one member a statement? That is all it says. A bug
> tells you what done means. A feature does not. Most of it is in someone's
> head. So the work before the code matters more than the code.

## Scene 3: Four steps
visual: slide
layout: steps
title: Before the code
bullets:
- Explore, in plan mode: nothing changes
- Get interviewed
- Write the spec, and read it
- Build one step at a time

> Four steps. Explore in plan mode. It can read and run commands, and edits
> are blocked until you approve.

> Get interviewed. Let it ask you what you left open.

> Write the spec, and read it. Changing a sentence costs seconds.

> Then build, one step at a time.

## Scene 4: Plan mode
visual: terminal
file: recordings/lab14-plan-mode.txt
focus: 1-2 | 3-4 | 5-9
code:
```
> Plan how to add the member statement that LAB.md asks for. Do
  not edit anything. …
⏺ I haven't edited anything. The product owner's answers aren't in
  the repo, so the plan has an interview step first.
  … 1. **Member not in the ledger:** is that an error (exit 2,
  `ledgerly: ...` on stderr) or an empty statement?
  … 4. **Name matching:** exact or case-insensitive? Does
  `--member Ben` work?
  … 6. **`--member` missing:** an error, or print every member?
```

> A recorded run, in plan mode. Plan the feature. Do not edit anything.

> It read the code, and came back with this. I haven't edited anything. And
> the answers I need are not in the repository.

> Then its questions. A member who is not in the ledger. Is that an error, or
> an empty statement? Is the name case sensitive? What if the member is
> missing? Every one of these is a decision. Unasked, each would be a guess.

## Scene 5: The spec
visual: code
lang: text
file: SPEC.md (written in the recorded run)
focus: 1-4 | 6-9 | 11-14
notes:
- What stops the feature growing
- Something a test can check
- Steps small enough to review one at a time
code:
```
## Out of scope
- Date filters. (The CSV has no dates.)
- Statements for several members at once.
- CSV output (or any format other than plain text).

## Done when
- An unknown member prints nothing on stdout, names the member on
  stderr, and exits 2.
- `net` equals `balances(ledger)[member]` for every known member.

## Steps
1. **Result type and totals.**
2. **Net equals balance.**
3. **Payer-only member.**
```

> With the answers, it wrote a spec. No code. Read three parts. Out of
> scope. This is what stops a feature growing.

> Done when. Each line is something a test can check.

> And steps. Seven of them, each one a change you can review.

## Scene 6: It flags its guesses
visual: terminal
file: recordings/lab14-write-the-spec.txt
focus: 1-2 | 3-6
code:
```
⏺ I wrote `SPEC.md` in the repo root and no code. Nothing is
  committed.
  … Please check these before approving. They weren't in the
  product owner's answers
  … 1. Names match exactly and case-sensitively, so `Ben` is not
  `ben`.
```

> Its report. A spec, and no code.

> And then, please check these before approving. They were not in the
> answers you gave me. Names are case sensitive. That is an assumption, and
> it says so. Now you decide, before a line is written.

## Scene 7: One step, then stop
visual: terminal
file: recordings/lab14-build-from-the-spec.txt
focus: 1-3 | 4-5 | 6-7
code:
```
> Build what SPEC.md describes, one step at a time, in the order
  it gives. Run 'uv run pytest' after each step and tell me what
  passed before you start the next. …
⏺ **Step 1 is done.** `uv run pytest` gives 27 passed: the 25
  existing tests plus 2 new ones.
  … Next is step 2 … Say if you want anything changed first.
  Otherwise I'll carry on.
```

> Then the build, from the spec alone. One step at a time, and tell me what
> passed before you start the next.

> Step one is done. Twenty-seven passed.

> And it stops. Say if you want anything changed first. That is a diff small
> enough to read. Commit it, and say carry on.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 14
bullets:
- Get interviewed: the answers are in the exercise page
- Read the spec before you approve it
- One step, one test run, one commit

> Your turn. Lab fourteen. Get interviewed. The product owner's answers are
> in the exercise page.

> Read the spec before you approve it.

> Then one step, one test run, one commit. Next. A failure nobody
> understands yet.
