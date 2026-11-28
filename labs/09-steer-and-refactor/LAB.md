# Lab 09: Steer a refactor without changing behaviour

`render` in `ledgerly/report.py` grew one flag at a time. It works, and two
finance teams paste its output into spreadsheets, so the output must not
change by a single character. Nobody wants to touch it. You will.

Work in this order, and stay in control of each step:

1. **Pin the behaviour first.** Have Claude write characterization tests in
   `tests/test_report_golden.py` that record what `render` prints today, for
   several ledgers and every option. Run them: they pass before any change.
2. **Commit.** That commit is your way back.
3. **Refactor in small steps**, running the tests after each. If a step goes
   wrong, press `Esc`, or use `/rewind`. Don't argue with a bad attempt.
4. Don't let the tests change during the refactor. If Claude edits a golden
   test to make it pass, that is the behaviour changing.

**Done when** `render` is short and readable, built from small helper
functions, and prints exactly what it printed before.
