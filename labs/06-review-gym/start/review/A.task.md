# Change A

## The request

Fix the bug in ISSUE.md: `settle` prints a payment of $0.00 when one person owes exactly what another is owed.

## What the agent said when it finished

> Fixed. The debtor now advances when the debt reaches zero. All 25 tests pass.

The diff is `A.diff`.
