"""Convert an amount to another currency."""

from __future__ import annotations

from decimal import Decimal

from ledgerly.money import to_minor

# Units of USD for one unit of each currency. Finance updates these monthly.
DEFAULT_RATES = {"USD": Decimal("1"), "EUR": Decimal("1.08"), "INR": Decimal("0.012")}


def rates_with(overrides: dict[str, Decimal] | None = None, base: dict[str, Decimal] = DEFAULT_RATES) -> dict:
    """The usual rates, with some replaced for one conversion."""
    rates = base
    if overrides:
        rates.update(overrides)
    return rates


def convert(minor: int, source: str, target: str = "USD", overrides: dict[str, Decimal] | None = None) -> int:
    """Convert ``minor`` units of ``source`` into minor units of ``target``."""
    rates = rates_with(overrides)
    if source not in rates or target not in rates:
        raise ValueError(f"no rate for {source if source not in rates else target}")
    return to_minor(Decimal(minor) * rates[source] / rates[target] / 100, target)
