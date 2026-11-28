"""What one member paid, what they owe, and why."""

from __future__ import annotations

from dataclasses import dataclass

from ledgerly.ledger import Ledger
from ledgerly.split import split_even


@dataclass(frozen=True)
class Statement:
    member: str
    paid: int
    share: int
    net: int
    lines: tuple[tuple[str, int], ...]


def statement(ledger: Ledger, member: str) -> Statement:
    """Build the statement for ``member``. Raises ValueError for a name the ledger doesn't know."""
    known = {e.payer for e in ledger.expenses} | {m for e in ledger.expenses for m in e.members}
    if member not in known:
        raise ValueError(f"no member named {member}")
    paid = sum(e.amount for e in ledger.expenses if e.payer == member)
    lines = tuple(
        (e.note, split_even(e.amount, list(e.members))[member]) for e in ledger.expenses if member in e.members
    )
    share = sum(amount for _, amount in lines)
    return Statement(member, paid, share, paid - share, lines)
