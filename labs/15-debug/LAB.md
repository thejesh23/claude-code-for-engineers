# Lab 15: Debug what you don't understand

CI went red last night. `CI-LOG.txt` is the failing job's output.

The odd part: the failing test passes when you run it on its own.

```bash
uv run pytest tests/test_rates.py::test_default_rate     # passes
uv run pytest tests/test_rates.py                        # fails
```

Find out **why** before anything is changed.

1. Give Claude the log and the two commands. Ask for the root cause, with
   evidence, and ask it not to change anything yet.
2. Check its explanation yourself: can you make the failure appear and
   disappear on demand?
3. Then the fix, in the code that is wrong. Not in the test.
4. Fill in `lab-15-diagnosis.toml`.

A flaky test tempts everyone the same way: skip it, retry it, reorder it, or
reset something inside the test. Each makes the red go away and leaves the
bug in production.

**Done when** the tests pass in any order, the test file is unchanged, and
your diagnosis names the cause.
