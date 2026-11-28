# Member statement

## Goal

One member can see what they paid, what their share of each expense was, and
their net position.

## Behaviour

- `statement(ledger, member)` returns the member, paid, share, net and one
  line per expense the member shares, in ledger order.
- `python -m ledgerly statement CSV --member NAME` prints the lines and the
  three totals as money, and exits 0.
- An unknown member is an error: a message naming the member on stderr,
  nothing on stdout, exit code 2.
- Someone who paid and shares nothing still gets a statement, with no lines.
- Net is paid minus share and always equals the member's balance.

## Out of scope

Date filters, several members at once, CSV output.

## Done when

`uv run pytest` passes, including tests for each bullet above.

## Steps

1. `statement()` and its tests.
2. The unknown-member error.
3. The `statement` command and `--member`.
