# Change F

## The request

`ledgerly report --top -3` should be an error: print a message and exit with code 2.

## What the agent said when it finished

> Negative values for --top are now handled. All tests pass.

The diff is `F.diff`.
