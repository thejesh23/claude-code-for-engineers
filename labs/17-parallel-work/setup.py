"""Build practice/merge-lab: a small repository with two branches that conflict."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

BODY = """    sign = "-" if minor < 0 else ""
    whole, fraction = divmod(abs(minor), 10**places)
    symbol = SYMBOLS.get(currency, currency + " ")
    text = f"{sign}{symbol}{whole:,}"
    if places:
        text += f".{fraction:0{places}d}"
    return text
"""
SIGNATURE = 'def format_money(minor: int, currency: str = "USD") -> str:\n'

ACCOUNTING = (
    'def format_money(minor: int, currency: str = "USD", accounting: bool = False) -> str:\n',
    """    whole, fraction = divmod(abs(minor), 10**places)
    symbol = SYMBOLS.get(currency, currency + " ")
    text = f"{symbol}{whole:,}"
    if places:
        text += f".{fraction:0{places}d}"
    if minor < 0:
        return f"({text})" if accounting else f"-{text}"
    return text
""",
    """from ledgerly.money import format_money


def test_accounting_negatives():
    assert format_money(-500, accounting=True) == "($5.00)"
    assert format_money(500, accounting=True) == "$5.00"
    assert format_money(-500) == "-$5.00"
""",
)
SEPARATOR = (
    'def format_money(minor: int, currency: str = "USD", separator: str = ",") -> str:\n',
    """    sign = "-" if minor < 0 else ""
    whole, fraction = divmod(abs(minor), 10**places)
    symbol = SYMBOLS.get(currency, currency + " ")
    text = f"{sign}{symbol}{whole:,}".replace(",", separator)
    if places:
        text += f".{fraction:0{places}d}"
    return text
""",
    """from ledgerly.money import format_money


def test_separator():
    assert format_money(123456, separator=" ") == "$1 234.56"
    assert format_money(123456) == "$1,234.56"
""",
)


def git(repo: Path, *args: str) -> str:
    identity = [
        "-c",
        "user.name=Course Lab",
        "-c",
        "user.email=lab@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "-c",
        "core.autocrlf=false",
    ]
    done = subprocess.run(
        ["git", *identity, *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    if done.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def branch(repo: Path, name: str, change: tuple[str, str, str], test_file: str, message: str) -> None:
    git(repo, "switch", "-q", "-c", name, "main")
    money = repo / "ledgerly" / "money.py"
    text = money.read_text(encoding="utf-8")
    assert SIGNATURE in text and BODY in text, "format_money changed; update labs/17-parallel-work/setup.py"
    money.write_text(text.replace(SIGNATURE, change[0]).replace(BODY, change[1]), encoding="utf-8", newline="\n")
    (repo / "tests" / test_file).write_text(change[2], encoding="utf-8", newline="\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message)


def setup(work: Path) -> None:
    repo = work.parent / "merge-lab"
    if repo.exists():
        print(f"  kept {repo.name}/ (delete it to start the lab again)")
        return
    repo.mkdir()
    shutil.copytree(work / "ledgerly", repo / "ledgerly", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(work / "tests", repo / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(work / "data", repo / "data")
    (repo / ".gitignore").write_text("__pycache__/\n.pytest_cache/\n", encoding="utf-8", newline="\n")
    # Its own pytest settings, so `uv run pytest` here tests this copy and not practice/ledgerly.
    (repo / "pytest.ini").write_text(
        "[pytest]\npythonpath = .\naddopts = --import-mode=importlib\n", encoding="utf-8", newline="\n"
    )
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Ledgerly as of today")
    branch(
        repo,
        "accounting-negatives",
        ACCOUNTING,
        "test_money_accounting.py",
        "Show negative amounts in parentheses on request",
    )
    branch(repo, "space-separator", SEPARATOR, "test_money_separator.py", "Let callers choose the thousands separator")
    git(repo, "switch", "-q", "main")
    print(f"  built {repo.name}/ with branches accounting-negatives and space-separator")
