"""Command line: ``python -m ledgerly <command> expenses.csv``."""

from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

from ledgerly.ledger import balances, load_csv
from ledgerly.money import format_money
from ledgerly.report import render
from ledgerly.settle import suggest
from ledgerly.statement import statement

EXPORTERS = {"v1": "export_v1"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ledgerly", description="Split shared expenses.")
    parser.add_argument("command", choices=["balances", "settle", "report", "export", "statement"])
    parser.add_argument("csv", type=Path, help="a file with payer,amount,members,note columns")
    parser.add_argument("--currency", default="USD")
    parser.add_argument("--format", default="v1", choices=sorted(EXPORTERS), help="for export")
    parser.add_argument("--top", type=int, default=0, help="for report: only the N largest expenses")
    parser.add_argument("--member", help="for statement")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        ledger = load_csv(args.csv, args.currency)
    except (OSError, ValueError) as error:
        print(f"ledgerly: {error}", file=sys.stderr)
        return 2
    if args.command == "statement":
        try:
            result = statement(ledger, args.member or "")
        except ValueError as error:
            print(f"ledgerly: {error}", file=sys.stderr)
            return 2
        for note, share in result.lines:
            print(f"{note}: {format_money(share, ledger.currency)}")
        for label, amount in (("paid", result.paid), ("share", result.share), ("net", result.net)):
            print(f"{label}: {format_money(amount, ledger.currency)}")
        return 0
    totals = balances(ledger)
    if args.command == "balances":
        for name, amount in totals.items():
            print(f"{name}: {format_money(amount, ledger.currency)}")
    elif args.command == "settle":
        for transfer in suggest(totals):
            print(f"{transfer.sender} pays {transfer.receiver} {format_money(transfer.amount, ledger.currency)}")
    elif args.command == "report":
        print(render(ledger, top=args.top), end="")
    else:
        exporter = importlib.import_module(f"ledgerly.legacy.{EXPORTERS[args.format]}")
        print(exporter.export(totals), end="")
    return 0
