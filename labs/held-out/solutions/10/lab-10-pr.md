# Stop settle from listing zero-amount payments

When one member owed exactly what another was owed, `ledgerly settle` printed an
extra payment of $0.00 between them.

`suggest` moved on to the next creditor when a credit reached zero, but only
moved on to the next debtor in an `elif`. When both reached zero in the same
step, the debtor stayed, and the next loop paid nothing. Both now advance.

Tested with `uv run pytest`. The new test in `tests/test_settle_regression.py`
uses the balances from the report; it fails before the change and passes after.

Fixes #12

AI use: Claude Code wrote the test and the fix. I read the diff, ran the test
before and after the change, and wrote this description.
