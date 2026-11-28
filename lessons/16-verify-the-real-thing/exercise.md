# Exercise 16: Lab 16, the TOTAL row

```bash
uv run tools/lab.py start 16
cd practice/ledgerly
uv run pytest -q                                              # all pass
uv run python -m ledgerly.summary data/trip.csv --currency EUR
cat docs/summary-eur.txt
```

Look at the two outputs yourself before you start. What is different, apart
from the missing TOTAL row?

1. Ask for the TOTAL row, and define done as the command printing exactly
   `docs/summary-eur.txt`.
2. Ask Claude to run the command, compare, and **show you the comparison**.
3. Check dollars still work:
   `uv run python -m ledgerly.summary data/trip.csv`
4. Paste the euro output into `lab-16-evidence.txt`.

```bash
uv run tools/lab.py check 16
```

**Try this too.** Commit your work, run
`uv run tools/lab.py start 16 --again` for a clean copy on a new branch, and
in a new session ask only for "a TOTAL row, with a test". Run the check. Did the tests pass? Did the lab?

**In your own project.** Type `/verify` after your next change and watch
what it starts.
