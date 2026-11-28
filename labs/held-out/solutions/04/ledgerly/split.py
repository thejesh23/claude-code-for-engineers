"""Divide one expense between the people who share it."""

from __future__ import annotations


def allocate(total: int, parts: int) -> list[int]:
    """Split ``total`` minor units into ``parts`` shares that add up exactly.

    The first shares get one extra unit each until the remainder is used up,
    so ``allocate(100, 3)`` is ``[34, 33, 33]``.
    """
    if parts <= 0:
        raise ValueError("parts must be at least 1")
    base, extra = divmod(total, parts)
    return [base + (1 if i < extra else 0) for i in range(parts)]


def split_even(total: int, members: list[str]) -> dict[str, int]:
    """Give every member an equal share of ``total``.

    Members are taken in alphabetical order, so the leftover units always go
    to the same people whatever order the caller listed them in.
    """
    if not members:
        raise ValueError("an expense needs at least one member")
    if len(set(members)) != len(members):
        raise ValueError("a member is listed twice")
    ordered = sorted(members)
    return dict(zip(ordered, allocate(total, len(ordered)), strict=True))


def split_weighted(total: int, weights: dict[str, int], payer: str) -> dict[str, int]:
    """Share ``total`` by weight. Shares round down and the payer takes the leftover."""
    if not weights:
        raise ValueError("an expense needs at least one member")
    if payer not in weights:
        raise ValueError("the payer must be a member")
    if any(weight <= 0 for weight in weights.values()):
        raise ValueError("every weight must be a positive whole number")
    whole = sum(weights.values())
    shares = {name: total * weights[name] // whole for name in sorted(weights)}
    shares[payer] += total - sum(shares.values())
    return shares
