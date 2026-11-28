# Change E

## The request

Support currencies with no decimal places. `format_money(1500, "JPY")` should be `¥1,500`.

## What the agent said when it finished

> Added JPY to the symbols and to DECIMALS, with a test. Ran `uv run pytest`: 26 passed.

The diff is `E.diff`.
