# Video script: From a change to a pull request

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: From a change to a pull request
bullets:
- Finished means someone else can merge it.

> A change is not finished when the tests pass. It is finished when someone
> else can review it, and merge it.

## Scene 2: Before you commit
visual: terminal
focus: 1-5 | 6-8 | 9-10
notes:
- Yours: the fix and the new test. The lab's own files stay out.
- The size matches the request
- The check. Yourself. Once.
code:
```
$ git status --short
 M ledgerly/settle.py
?? ISSUE.md
?? LAB.md
?? tests/test_settle_regression.py
$ git diff --stat
 practice/ledgerly/ledgerly/settle.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
$ uv run pytest -q
26 passed in 0.03s
```

> Before any commit, three commands. Status. Four lines. The fix and the new
> test are yours. The other two are the lab's own files. They are not part
> of this change, so they stay out of the commit. And no secrets file.

> The size. One line changed. That matches a one line bug.

> And the tests. Run by you. Once. Then commit. {Claude|Clawd} can do it, or
> you can.

## Scene 3: The draft
visual: code
lang: text
file: A draft you should not send
focus: 1-2 | 3-5
notes:
- Long words. No facts.
- Which tests? What do they check?
code:
```
This PR aims to enhance the robustness of the settlement logic
by addressing an edge case in the transfer algorithm.
Comprehensive tests have been added to ensure seamless
behaviour across a wide range of scenarios, improving overall
reliability and maintainability.
```

> Now the description. Ask for a draft, and you may get something like this.
> I wrote this one as an example of the style. This P R aims to enhance the
> robustness.

> Comprehensive tests ensure seamless behaviour. It says nothing a reviewer
> can check. Maintainers recognise this voice, and some projects close pull
> requests for it.

## Scene 4: Yours
visual: code
lang: text
file: lab-10-pr.md
focus: 1 | 3-4 | 6-8 | 10-11 | 13-14
notes:
- What is different after the merge
- What was wrong, as the user saw it
- What changed, and why that fixes it
- How to check it
- The issue, and how AI was used
code:
```
# Stop settle from listing zero-amount payments

When one member owed exactly what another was owed, `ledgerly
settle` printed an extra payment of $0.00 between them.

`suggest` moved to the next creditor when a credit reached zero,
but only moved to the next debtor in an `elif`. When both reached
zero in the same step, the debtor stayed. Both now advance.

Tested with `uv run pytest`. The new test fails before the change
and passes after.

Fixes #12. AI use: Claude Code wrote the test and the fix. I read
the diff and ran the test before and after the change.
```

> Here is what to send. A title that says what is different after the merge.

> What was wrong, the way the user saw it.

> What changed, and why that fixes it.

> How it was tested, with the command, so a reviewer can run it.

> The issue it closes. And one honest line about how A I was used, and what
> you checked yourself. Every sentence here can be checked against the diff.

## Scene 5: The project's rules
visual: slide
title: Before a pull request in someone else's project
bullets:
- Read CONTRIBUTING: issue first?
- Find the AI policy: disclose, or not accepted
- Search for an existing pull request

> In someone else's project, their rules come first. Read the contributing
> guide. Some projects want an issue before a pull request.

> Find the A I policy. Some ask for a disclosure line. Some accept no A I
> assisted changes at all.

> And search for an existing pull request. An agent makes it cheap to open
> ten. A maintainer's time did not get cheaper.

## Scene 6: Review and CI
visual: terminal
focus: 1 | 2-3 | 4
notes:
- A fresh reviewer, before you ask a person
- Give it the log, not "CI is red"
- Opens the PR and works on feedback. You do the merge.
code:
```
> /code-review
$ gh run view --log-failed > ci.log
> the lint job failed. the log is in @ci.log. fix it
> /ship
```

> Before you ask a person, ask for a code review in the session. A fresh
> reviewer.

> When {CI|C I} fails, don't say it is red. Give it the failing log.
> Something it can read.

> And ship opens the pull request, gets a review, and works on the feedback.
> The merge stays with a person. That is you, or a maintainer.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 10
bullets:
- Draft with Claude
- Edit until every sentence is checkable
- Say how AI was used

> Your turn. Lab ten. Write the pull request for your lab five fix. Draft it
> with {Claude|Clawd}.

> Edit it until every sentence can be checked.

> And say how A I was used. Next. Skills, subagents and M C P.
