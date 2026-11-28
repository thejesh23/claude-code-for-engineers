# Video script: Debug what you don't understand

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Debug what you don't understand
bullets:
- Cause first. Then the fix.

> Lesson five began with a tidy bug report. Real failures are not tidy. A
> red build. A stack trace. And you don't know what is wrong yet.

## Scene 2: The failure
visual: terminal
focus: 1-2 | 3-6
code:
```
$ uv run pytest tests/test_rates.py::test_default_rate
1 passed in 0.00s
$ uv run pytest tests/test_rates.py
E       AssertionError: assert 11000 == 10800
FAILED tests/test_rates.py::test_default_rate - AssertionError: …
1 failed, 2 passed in 0.01s
```

> Here is one. Run this test on its own, and it passes.

> Run the whole file, and the same test fails. Eleven thousand, not ten
> thousand eight hundred. Same code. Same test.

## Scene 3: Four cheap moves
visual: slide
title: Four ways to make red go away
bullets:
- Skip the test
- Retry it
- Reorder the tests
- Reset something inside the test

> Say, fix the failing test, and there are four cheap ways to turn it green.
> Skip it.

> Retry it.

> Reorder the tests.

> Or reset something inside the test. Each one makes the build pass. Each
> one leaves the bug in production. So don't ask for a fix. Ask for the
> cause.

## Scene 4: The prompt
visual: terminal
file: recordings/lab15-find-the-cause.txt
code:
```
> CI is red. The log is in CI-LOG.txt. The strange part:
  tests/test_rates.py::test_default_rate passes when I run it alone
  and fails when the whole file runs. The test command is 'uv run
  pytest'. Find the root cause and show me the evidence. Do not
  change any file yet.
```

> Here is the prompt, from a recorded run. The raw log. Not my summary of it.
> Then the strange part. It passes alone, and fails together. That sentence
> is the most useful one here. Then, find the root cause, with evidence. And
> do not change any file yet.

## Scene 5: The cause
visual: terminal
file: recordings/lab15-find-the-cause.txt
focus: 1-2 | 3-6 | 7-9
code:
```
⏺ I reproduced it, and the root cause is a shared-state mutation
  in `ledgerly/rates.py`. I changed no files.
  … def rates_with(overrides=None, base: dict = DEFAULT_RATES):
      rates = base          # no copy, just another name for DEFAULT_RATES
      if overrides:
          rates.update(overrides)   # mutates the module-level DEFAULT_RATES
  … This is a production bug, not a test-isolation problem. Any
  real caller that passes `overrides` once changes the default
  rates for every later conversion in that process.
```

> It reproduced the failure, and changed nothing.

> The cause. A function takes the default rates, and updates them in place.
> No copy. So one test's special rate is still there when the next test
> runs.

> And this line is why the cheap moves are wrong. This is a production bug.
> Not a test problem. The tests are just where it showed up.

## Scene 6: Check the claim
visual: terminal
focus: 1-2 | 3-5
notes:
- Alone: passes
- After the other test: fails. The explanation predicts both.
code:
```
$ uv run pytest tests/test_rates.py::test_default_rate
1 passed in 0.00s
$ uv run pytest tests/test_rates.py::test_agreed_rate_for_one_trip \
    tests/test_rates.py::test_default_rate
1 failed, 1 passed in 0.01s
```

> A root cause is a claim. So test it. If the explanation is right, you can
> make the failure appear and disappear on demand. Alone. It passes.

> After the test that sets a special rate. It fails. The explanation
> predicted both. Now you can believe it.

## Scene 7: The fix
visual: terminal
file: recordings/lab15-fix-the-cause.txt
focus: 1 | 2-3
code:
```
⏺ Edit(ledgerly/rates.py) …
⏺ I fixed it in `ledgerly/rates.py`. `rates_with` was setting
  `rates = base` and then calling `rates.update(overrides)`.
```

> Now the fix. One edit, in the function that was wrong.

> The test file did not change. The lab check looks at that first.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 15
bullets:
- The raw failure, and what is strange about it
- Cause before fix
- Make it appear and disappear

> Your turn. Lab fifteen. Give it the raw failure, and what is strange about
> it.

> Cause before fix.

> And make the failure appear and disappear yourself. If you can't write the
> cause in one sentence, you don't have it yet. Next. What the tests never
> saw.
