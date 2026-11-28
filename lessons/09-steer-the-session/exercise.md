# Exercise 09: Lab 09, refactor `render`

```bash
uv run tools/lab.py start 09
cd practice/ledgerly
claude
```

`render` in `ledgerly/report.py` must come out short, built from helpers,
and printing exactly what it printed before.

1. **Pin first.** Ask for characterization tests in
   `tests/test_report_golden.py`: several ledgers, every option, narrow
   widths, long notes, a settled member, `top` larger than the list. Run
   them before any change.
2. **Commit** the tests yourself.
3. **Refactor in steps.** After each step, the tests.
4. **Practise the controls on purpose**, at least once each:
   - press `Esc` in the middle of an edit and redirect;
   - `/rewind` one step and take a different approach;
   - `/btw what does the top option do when it is larger than the list?`
5. If a golden test "needs updating" during the refactor, stop. That is the
   behaviour changing.

```bash
uv run tools/lab.py check 09
```

If the check finds an input that prints differently, your golden tests
missed it. Go back to your commit, add that case, and refactor again.
