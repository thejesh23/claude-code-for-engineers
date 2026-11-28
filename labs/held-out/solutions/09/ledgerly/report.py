"""The plain-text report printed by ``ledgerly report``."""

from __future__ import annotations

from ledgerly.ledger import Expense, Ledger, balances
from ledgerly.money import format_money
from ledgerly.settle import suggest


def _row(left: str, right: str, width: int) -> str:
    return left + " " * (width - len(left) - len(right)) + right


def _shown(ledger: Ledger, top: int) -> list[Expense]:
    if not top:
        return list(ledger.expenses)
    return sorted(ledger.expenses, key=lambda e: (-e.amount, e.payer))[:top]


def _expense_row(number: int, expense: Expense, currency: str, width: int, show_notes: bool) -> str:
    amount = format_money(expense.amount, currency)
    left = f"{number}. {expense.payer}"
    if show_notes and expense.note:
        left += f" ({expense.note})"
    if len(left) + len(amount) + 1 > width:
        left = left[: width - len(amount) - 4] + "..."
    return _row(left, amount, width)


def _balance_row(name: str, value: int, currency: str, width: int) -> str:
    if value > 0:
        return _row(f"{name} is owed", format_money(value, currency), width)
    if value < 0:
        return _row(f"{name} owes", format_money(-value, currency), width)
    return _row(f"{name} is settled", "", width)


def _expenses(ledger: Ledger, width: int, show_notes: bool, top: int) -> list[str]:
    shown = _shown(ledger, top)
    partial = bool(top) and top < len(ledger.expenses)
    label = f"Top {len(shown)} of {len(ledger.expenses)}" if partial else "Total"
    total = format_money(sum(e.amount for e in shown), ledger.currency)
    rows = [_expense_row(n, e, ledger.currency, width, show_notes) for n, e in enumerate(shown, start=1)]
    return ["EXPENSES", "-" * width, *rows, "-" * width, _row(label, total, width)]


def _settle_up(totals: dict[str, int], currency: str, width: int) -> list[str]:
    transfers = suggest(totals)
    rows = [_row(f"{t.sender} -> {t.receiver}", format_money(t.amount, currency), width) for t in transfers]
    return ["SETTLE UP", "-" * width, *(rows or ["Nothing to pay."])]


def render(ledger: Ledger, width: int = 40, show_notes: bool = True, top: int = 0) -> str:
    totals = balances(ledger)
    owed = [_balance_row(name, value, ledger.currency, width) for name, value in totals.items()]
    out = [*_expenses(ledger, width, show_notes, top), "", "BALANCES", "-" * width, *owed, ""]
    out += _settle_up(totals, ledger.currency, width)
    return "\n".join(out) + "\n"
