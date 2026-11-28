"""One line per member: what they paid and what their share was.

python -m ledgerly.summary data/trip.csv --currency EUR
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ledgerly.ledger import Ledger, load_csv
from ledgerly.money import format_money
from ledgerly.split import split_even


def summarise(ledger: Ledger) -> list[tuple[str, int, int]]:
    """``(member, paid, share)`` for everyone in the ledger, by name."""
    paid: dict[str, int] = {}
    share: dict[str, int] = {}
    for expense in ledger.expenses:
        paid[expense.payer] = paid.get(expense.payer, 0) + expense.amount
        for member, amount in split_even(expense.amount, list(expense.members)).items():
            share[member] = share.get(member, 0) + amount
    return [(name, paid.get(name, 0), share.get(name, 0)) for name in sorted(paid.keys() | share.keys())]


def render(ledger: Ledger) -> str:
    lines = [f"{'MEMBER':<10}{'PAID':>12}{'SHARE':>12}"]
    rows = summarise(ledger)
    rows.append(("TOTAL", sum(paid for _, paid, _ in rows), sum(share for _, _, share in rows)))
    for name, paid, share in rows:
        cells = format_money(paid, ledger.currency), format_money(share, ledger.currency)
        lines.append(f"{name:<10}{cells[0]:>12}{cells[1]:>12}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ledgerly.summary")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--currency", default="USD")
    args = parser.parse_args(argv)
    print(render(load_csv(args.csv, args.currency)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
