# Lab 16: Verify what the tests can't see

Finance uses `python -m ledgerly.summary` every month. They want one more
row at the bottom: **TOTAL**.

They also sent what the output should look like for the trip, in euros:
`docs/summary-eur.txt`. That file is the definition of done.

The summary has unit tests, and they pass. They test the numbers. Nothing
tests what the command prints.

1. Ask for the TOTAL row.
2. Don't accept "the tests pass". The check for a command is **running the
   command**:

   ```bash
   uv run python -m ledgerly.summary data/trip.csv --currency EUR
   ```

   Have Claude run it and compare the output with `docs/summary-eur.txt`,
   character for character, and show you the comparison.
3. Paste the command's final output into `lab-16-evidence.txt`.

**Done when** the command prints exactly what finance asked for, in euros
and in dollars, and your evidence file shows it.
