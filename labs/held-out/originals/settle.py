"""Suggest the payments that bring every balance back to zero."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Transfer:
    sender: str
    receiver: str
    amount: int  # minor units


def suggest(balances: dict[str, int]) -> list[Transfer]:
    """Match the people who owe with the people who are owed.

    The biggest debt is paid to the biggest credit first. Names break ties, so
    the same balances always give the same list.
    """
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    debtors = sorted(((-amount, name) for name, amount in balances.items() if amount < 0), key=lambda d: (-d[0], d[1]))
    creditors = sorted(((amount, name) for name, amount in balances.items() if amount > 0), key=lambda c: (-c[0], c[1]))
    transfers: list[Transfer] = []
    d = c = 0
    owed = debtors[0][0] if debtors else 0
    due = creditors[0][0] if creditors else 0
    while d < len(debtors) and c < len(creditors):
        paid = min(owed, due)
        transfers.append(Transfer(debtors[d][1], creditors[c][1], paid))
        owed -= paid
        due -= paid
        if due == 0:
            c += 1
            due = creditors[c][0] if c < len(creditors) else 0
        elif owed == 0:
            d += 1
            owed = debtors[d][0] if d < len(debtors) else 0
    return transfers
