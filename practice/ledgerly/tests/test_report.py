from pathlib import Path

from ledgerly.ledger import load_csv
from ledgerly.report import render

TRIP = Path(__file__).parent.parent / "data" / "trip.csv"


def test_report_sections():
    text = render(load_csv(TRIP))
    assert text.splitlines()[0] == "EXPENSES"
    assert "Total                            $465.05" in text
    assert "chen -> asha                     $107.62" in text


def test_report_top():
    text = render(load_csv(TRIP), top=2)
    assert "Top 2 of 5" in text
    assert "fuel" not in text
