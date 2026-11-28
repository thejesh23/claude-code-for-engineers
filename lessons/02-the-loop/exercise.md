# Exercise 02: Lab 02, your first fix

```bash
uv run tools/lab.py start 02
cd practice/ledgerly
uv run pytest -q        # one test fails
claude
```

1. Give Claude the task in your own words, or use the prompt from the lesson.
2. **Watch the first minute.** Which files does it read? Which commands does
   it run?
3. When it says it is done, read the diff before you believe it:

   ```bash
   git diff
   ```

   Did it change the test? Did it change anything you didn't expect?
4. Run the check from the repository root:

   ```bash
   uv run tools/lab.py check 02
   ```

**If the check says the held-out cases fail,** the fix handles the one
example in the test and nothing else. Ask Claude what other inputs the change
affects, and try again.

**Try this too.** Commit your work (`git add -A && git commit -m "Lab 02"`),
then get a clean copy of the lab on a new branch:
`uv run tools/lab.py start 02 --again`. In a new session give a lazier
prompt: `make the failing test pass`. Compare the two diffs
(`git diff lab-02 lab-02-2 -- practice/ledgerly/ledgerly`).
