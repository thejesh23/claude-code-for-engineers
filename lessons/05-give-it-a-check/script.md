# Video script: Give Claude a check to run

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Give Claude a check to run
bullets:
- The second reason a session goes wrong.

> {Claude|Clawd} stops when the work looks done. If it has nothing to run
> that says pass or fail, looks done is all it has. And then you are the test
> suite.

## Scene 2: The bug report
visual: code
lang: text
file: ISSUE.md
focus: 1 | 3-5
notes:
- A real-looking report
- Three payments. The middle one is for nothing.
code:
```
# settle prints a payment of $0.00

ben pays asha $5.00
ben pays chen $0.00
dev pays chen $3.00
```

> Here is a bug report. Settle prints a payment of zero dollars.

> Three payments, and the middle one is for nothing. You could say, fix this.
> You would get a fix. Would you know it works?

## Scene 3: The prompt
visual: terminal
file: recordings/lab05-check-first.txt
code:
```
> Read ISSUE.md. First write a regression test in
  tests/test_settle_regression.py that fails because of this bug.
  Run it with 'uv run pytest' and show me the failure. Then fix the
  bug and run the whole suite. Show me the commands you ran and
  their output as evidence.
```

> So ask for the check first. Write a test that fails because of this bug.
> Run it, and show me the failure. Then fix it. Then run everything. And show
> me the output as evidence. The order is the point.

## Scene 4: Red
visual: terminal
file: recordings/lab05-check-first.txt
focus: 1 | 2-8
code:
```
⏺ Write(tests/test_settle_regression.py) …
⏺ Bash(uv run pytest tests/test_settle_regression.py 2>&1)
  ⎿ Exit code 1 …
    ============================== 1 failed in 0.02s ==============
  … 1. Before the fix, I ran `uv run pytest
  tests/test_settle_regression.py`. It failed: …
     E  At index 1 diff: Transfer(sender='ben', receiver='chen',
     amount=0) != Transfer(sender='dev', receiver='chen', amount=300)
```

> It writes the test.

> It runs it. And it fails. Good. And its report shows why. A transfer from
> Ben to Chen, amount zero. That is the bug from the report, caught by a test. Now we have
> a check.

## Scene 5: Green
visual: terminal
file: recordings/lab05-check-first.txt
focus: 1 | 2-3 | 4-5
code:
```
⏺ Edit(ledgerly/settle.py) …
⏺ Bash(uv run pytest 2>&1) …
  ⎿ … ============================== 26 passed in 0.03s ===========
⏺ I wrote the regression test, watched it fail on the bug, fixed
  the bug, and the whole suite now passes (26 tests).
```

> Then one edit.

> The whole suite. Twenty-six passed.

> And the report says it in order. Wrote the test. Watched it fail. Fixed
> the bug. The suite passes. Each of those has output behind it.

## Scene 6: The lab check
visual: terminal
focus: 1-3 | 4-6
code:
```
$ uv run tools/lab.py check 05
✔ tests/test_settle_regression.py exists
✔ Your regression test fails on the old code
✔ Your regression test passes on your code
✔ The project's own tests pass
✔ Held-out cases pass (no zero payments, every balance settles, …)
Lab 05: PASS (5/5)
```

> The lab check does something a little unkind. It takes your new test, and
> runs it against the old, broken code. It has to fail there. A test written
> after the fix often passes on the old code too. Then it proves nothing.

> Then your code, the project's tests, and three hundred held-out cases.

## Scene 7: How strict
visual: slide
layout: steps
title: The same check, from asked to enforced
bullets:
- In the prompt: "keep going until the tests pass"
- A goal: a second model checks after every turn
- A Stop hook: Claude Code runs it, every time
- A fresh reviewer: /code-review

> You can make a check as strict as you need. In the prompt. Keep going until
> the tests pass. {Claude|Clawd} decides when it is satisfied.

> As a goal. A second model checks the condition after every turn. That is
> for long runs you are not watching.

> As a stop hook. The harness runs your check whenever {Claude|Clawd} tries
> to finish. Every time.

> Or a reviewer that never saw the conversation. Whichever you use, ask for
> evidence. The command, and its output.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 05
bullets:
- The failing test first
- Then the fix
- Read the evidence, then run the check

> Your turn. Lab five. The failing test first.

> Then the fix.

> Read the evidence, then run the check. Next, the skill this course is named
> for. Reading the diff.
