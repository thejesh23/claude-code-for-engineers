"""Load expenses and work out each member's balance."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from ledgerly.money import parse_amount
from ledgerly.split import split_even


@dataclass(frozen=True)
class Expense:
    payer: str
    amount: int  # minor units
    members: tuple[str, ...]
    note: str = ""


@dataclass(frozen=True)
class Ledger:
    currency: str
    expenses: tuple[Expense, ...]


def load_csv(path: Path, currency: str = "USD") -> Ledger:
    """Read ``payer,amount,members,note`` rows. Members are separated by ``;``."""
    expenses = []
    with path.open(newline="", encoding="utf-8") as handle:
        for number, row in enumerate(csv.DictReader(handle), start=2):
            try:
                amount = parse_amount(row["amount"], currency)
            except ValueError as error:
                raise ValueError(f"{path.name} line {number}: {error}") from None
            members = tuple(name.strip() for name in row["members"].split(";") if name.strip())
            expenses.append(Expense(row["payer"].strip(), amount, members, row.get("note", "").strip()))
    return Ledger(currency, tuple(expenses))


def balances(ledger: Ledger) -> dict[str, int]:
    """Net position per member. Positive: the group owes them. Negative: they owe.

    Balances are always in USD.
    """
    totals: dict[str, int] = {}
    for expense in ledger.expenses:
        totals[expense.payer] = totals.get(expense.payer, 0) + expense.amount
        for member, share in split_even(expense.amount, list(expense.members)).items():
            totals[member] = totals.get(member, 0) - share
    return dict(sorted(totals.items()))
