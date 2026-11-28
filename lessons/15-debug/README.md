# Lesson 15: Debug what you don't understand

**Time:** 3 minute video · 35 minute lab
**Lab:** `uv run tools/lab.py start 15`

Lesson 05 started from a clean bug report. Real failures arrive as a red CI
job, a stack trace, or "it works on my machine". You don't know what is
wrong yet, and neither does Claude.

The risk here is specific. Asked to "fix the failing test", an agent can
make the test pass in ways that leave the bug where it is.

## The four cheap ways to make red go away

| Move | Why it is wrong |
|---|---|
| Skip or `xfail` the test | The bug ships |
| Retry until it passes | The bug ships, slower |
| Reorder the tests | The bug ships, and now the order matters |
| Reset state inside the test | Production has no test to reset it |

Each turns the build green. Each is a diff you will be shown one day. Read
the test files first (Lesson 06).

## Cause before fix

Split the work in two, and don't let the second half start early.

```text
CI is red. The log is in CI-LOG.txt. test_default_rate passes when I run it
alone and fails when the whole file runs. Find the root cause and show me the
evidence. Do not change any file yet.
```

What makes that prompt work:

- **The raw failure**, not your summary of it. Give the log, the stack
  trace, the exact command. `cat error.log | claude -p "what is going on"`
  works too.
- **What is strange about it.** "Passes alone, fails together" is the most
  useful sentence in the prompt.
- **How to reproduce.** Two commands.
- **"Do not change anything yet."** A diagnosis you can check is worth more
  than a fix you can't.

For a hard one, raise the effort first: `/effort high` (Lesson 08).

## Check the explanation

A root cause is a claim. It is right when you can make the failure appear
and disappear on demand.

```bash
uv run pytest tests/test_rates.py::test_default_rate                       # passes
uv run pytest tests/test_rates.py::test_agreed_rate_for_one_trip \
              tests/test_rates.py::test_default_rate                       # fails
```

If the explanation predicts both results, it is probably right. If you
can't write the cause in one sentence, you don't have it yet.

## Then fix the cause

The fix goes where the cause is. Here that is one function that changes
something it does not own. The test file doesn't change.

## Patterns worth knowing

| Symptom | Usual cause |
|---|---|
| Passes alone, fails in the suite | Shared state: a module-level value, a mutable default, a cache, a file |
| Fails alone, passes in the suite | It depends on something an earlier test set up |
| Fails sometimes | Time, randomness, ordering of a set or dict, a race |
| Fails only in CI | A different version, locale, timezone, or missing environment variable |

Now the [exercise](exercise.md).
