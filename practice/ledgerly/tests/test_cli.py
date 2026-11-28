from pathlib import Path

from ledgerly.cli import main

TRIP = str(Path(__file__).parent.parent / "data" / "trip.csv")


def test_settle(capsys):
    assert main(["settle", TRIP]) == 0
    assert "pays" in capsys.readouterr().out


def test_export_v1(capsys):
    assert main(["export", TRIP]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 4
    assert all(line.count(",") == 1 for line in lines)


def test_missing_file(capsys):
    assert main(["balances", "nope.csv"]) == 2
    assert "ledgerly:" in capsys.readouterr().err
