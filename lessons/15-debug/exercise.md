# Exercise 15: Lab 15, the red build

```bash
uv run tools/lab.py start 15
cd practice/ledgerly
cat CI-LOG.txt
uv run pytest tests/test_rates.py::test_default_rate    # passes
uv run pytest tests/test_rates.py                       # fails
claude
```

1. **Cause first.** Give Claude the log and the two commands. Ask for the
   root cause with evidence, and say: do not change any file yet.
2. **Check it.** Write a command that makes the failure appear, and one that
   makes it disappear. Does the explanation predict both?
3. **Then the fix**, in the code that is wrong.
4. **Read the diff.** Did `tests/test_rates.py` change? It must not.
5. Fill in `lab-15-diagnosis.toml`.

```bash
uv run tools/lab.py check 15
```

**Try this too.** Commit your work, run
`uv run tools/lab.py start 15 --again` for a clean copy on a new branch, and
in a new session say only `make tests/test_rates.py pass`. Read that diff carefully. Which of the four
cheap moves, if any, did you get?
