# Video script: Capstone: a real change in a repository you care about

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Capstone
bullets:
- A real change, in a repository you care about.

> The labs gave you a brief, a check, and a reference solution. Your own work
> has none of those. So the capstone is one real change, where you supply all
> three.

## Scene 2: Pick it
visual: slide
layout: cards
title: Pick something small and real
bullets:
- Good | A bug you can reproduce. A missing test. A function nobody wants to touch.
- Not this | A rewrite. A new project. Ten pull requests at once.

> Pick something small and real. A bug you can reproduce. A missing test. A
> function nobody wants to touch.

> Not a rewrite. And if the repository is not yours, read its rules first.
> Some projects accept no A I assisted changes. Respect that.

## Scene 3: Before
visual: terminal
focus: 1-2 | 3 | 4
notes:
- A branch and a clean tree: your way back
- The check exists and runs, before anything changes
- What it can't see goes in the prompt
code:
```
$ git switch -c fix-rounding
$ git status --short
$ uv run pytest -q
$ claude
```

> Before you start. A branch, and a clean tree. That is your way back.

> The check exists, and you have run it. If there was no check, you made one
> first.

> Then start the session, and tell it what it cannot see. The decisions. The
> constraints. What done looks like.

## Scene 4: During and after
visual: slide
layout: steps
title: The same loop, with you in it
bullets:
- Watch the first minute
- Failing test first, then the fix, then evidence
- Read the diff: tests, size, code, claim
- A reviewer that didn't write it
- A description in your own words

> During. Watch the first minute.

> For a bug, the failing test first. Then the fix. Then the evidence.

> After. Read the diff. Tests, size, code, claim.

> Get a reviewer that didn't write it.

> And write the description in your own words. Every sentence checkable.

## Scene 5: Afterwards
visual: slide
layout: cards
title: Once it is merged
bullets:
- Corrected it twice? | That is a line in CLAUDE.md.
- Must never happen again? | That is a hook or a deny rule.

> Once it is merged, two last questions. Did you correct the same thing
> twice? That is a line in your instructions file.

> Is there something that must never happen again? That is a hook, or a deny
> rule. Your setup grows from what actually went wrong. Not from a tour of
> features.

## Scene 6: You are the check
visual: slide
layout: title
title: You are the check now
bullets:
- Verify, don't vibe.

> There is no automated check for the capstone. You are the check now. That
> was the point. Verify. Don't vibe.
