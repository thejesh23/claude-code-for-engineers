# Lab 02: Your first fix in code you didn't write

A user reports that `ledgerly balances` rejects the CSV their bank exports.
Amounts in that file look like `1,234.50`, and every such row fails with
"not an amount".

`tests/test_money_thousands.py` reproduces the report. It fails today.

**Done when** `uv run pytest` passes, and amounts with thousands separators
load like any other amount.
