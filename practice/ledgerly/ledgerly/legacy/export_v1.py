"""The first export format: one ``name,balance`` line per member, in cents.

Two finance spreadsheets still import this format every month, so it stays
exactly as it is. New code should not copy it: it predates ``money.py``.
"""

from __future__ import annotations


def export(balances: dict[str, int]) -> str:
    lines = []
    for name in balances:
        lines.append(name + "," + str(balances[name]))
    return "\n".join(lines) + "\n"
