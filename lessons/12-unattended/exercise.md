# Exercise 12: Lab 12, a batch run you can trust

```bash
uv run tools/lab.py start 12
cd practice/ledgerly
```

1. Answer the five questions in `lab-12-preflight.toml`, for this run.
2. Finish `lab-12-run.sh`: tools it may use, `dontAsk`, a limit.
3. **Two files first.** Change the loop to `ledgerly/split.py
   ledgerly/money.py` and run it.
4. Read `git diff`. Did it change only docstrings? Did it remove anything
   worth keeping? Fix the prompt if so.
5. Then the rest, and read the diff again before you commit anything.

```bash
uv run tools/lab.py check 12
```

The check reads your script and your answers. It does not run the script.

**Try this too.** Remove `Bash(uv run pytest *)` from the allowed tools and
run one file. What does Claude report? Compare with
`recordings/lab12-denied-command.txt`.
