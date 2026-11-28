"""Money is stored as an integer number of minor units (cents for USD).

Floats never hold money in this project: 0.1 + 0.2 is not 0.3.
"""

from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

# "1,234.50": commas only as thousands separators, in groups of three.
GROUPED = re.compile(r"[+-]?\d{1,3}(,\d{3})+(\.\d*)?")

SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "INR": "₹"}

# Digits after the decimal point, per currency. Anything not listed has 2.
DECIMALS: dict[str, int] = {}


def decimals(currency: str) -> int:
    return DECIMALS.get(currency, 2)


def parse_amount(text: str, currency: str = "USD") -> int:
    """Turn ``"12.50"`` into ``1250`` minor units.

    Raises ValueError for anything that is not a plain amount, and for more
    decimal places than the currency has.
    """
    cleaned = text.strip()
    if GROUPED.fullmatch(cleaned):
        cleaned = cleaned.replace(",", "")
    try:
        amount = Decimal(cleaned)
    except InvalidOperation:
        raise ValueError(f"not an amount: {text!r}") from None
    if not amount.is_finite():
        raise ValueError(f"not an amount: {text!r}")
    places = decimals(currency)
    scaled = amount.scaleb(places)
    if scaled != scaled.to_integral_value():
        raise ValueError(f"{text!r} has more than {places} decimal places")
    return int(scaled)


def to_minor(amount: Decimal, currency: str = "USD") -> int:
    """Round a Decimal amount to minor units, halves away from zero."""
    return int(amount.scaleb(decimals(currency)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def format_money(minor: int, currency: str = "USD") -> str:
    """Turn ``123456`` into ``"$1,234.56"``. Negative amounts read ``"-$5.00"``."""
    places = decimals(currency)
    sign = "-" if minor < 0 else ""
    whole, fraction = divmod(abs(minor), 10**places)
    symbol = SYMBOLS.get(currency, currency + " ")
    text = f"{sign}{symbol}{whole:,}"
    if places:
        text += f".{fraction:0{places}d}"
    return text
