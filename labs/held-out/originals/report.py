"""The plain-text report printed by ``ledgerly report``."""

from __future__ import annotations

from ledgerly.ledger import Ledger, balances
from ledgerly.money import format_money
from ledgerly.settle import suggest


def render(ledger: Ledger, width: int = 40, show_notes: bool = True, top: int = 0) -> str:
    # Grown one flag at a time since 0.1. It works, and nobody likes reading it.
    out = []
    out.append("EXPENSES")
    out.append("-" * width)
    n = 0
    tot = 0
    exps = list(ledger.expenses)
    if top:
        exps2 = []
        for e in exps:
            exps2.append(e)
        exps2.sort(key=lambda e: (-e.amount, e.payer))
        exps = exps2[:top]
    for e in exps:
        n = n + 1
        m = format_money(e.amount, ledger.currency)
        if show_notes:
            if e.note:
                left = str(n) + ". " + e.payer + " (" + e.note + ")"
            else:
                left = str(n) + ". " + e.payer
        else:
            left = str(n) + ". " + e.payer
        if len(left) + len(m) + 1 > width:
            left = left[: width - len(m) - 4] + "..."
        out.append(left + " " * (width - len(left) - len(m)) + m)
        tot = tot + e.amount
    out.append("-" * width)
    t = format_money(tot, ledger.currency)
    if top:
        if top < len(ledger.expenses):
            lab = "Top " + str(len(exps)) + " of " + str(len(ledger.expenses))
        else:
            lab = "Total"
    else:
        lab = "Total"
    out.append(lab + " " * (width - len(lab) - len(t)) + t)
    out.append("")
    out.append("BALANCES")
    out.append("-" * width)
    b = balances(ledger)
    for k in b:
        v = b[k]
        m = format_money(v, ledger.currency)
        if v > 0:
            w = "is owed"
        else:
            if v < 0:
                w = "owes"
                m = format_money(-v, ledger.currency)
            else:
                w = "is settled"
                m = ""
        left = k + " " + w
        out.append(left + " " * (width - len(left) - len(m)) + m)
    out.append("")
    out.append("SETTLE UP")
    out.append("-" * width)
    s = suggest(b)
    if len(s) == 0:
        out.append("Nothing to pay.")
    else:
        for x in s:
            m = format_money(x.amount, ledger.currency)
            left = x.sender + " -> " + x.receiver
            out.append(left + " " * (width - len(left) - len(m)) + m)
    return "\n".join(out) + "\n"
