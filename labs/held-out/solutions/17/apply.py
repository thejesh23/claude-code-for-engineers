"""Reference solution for Lab 17: merge both branches and resolve the conflict by keeping both features."""

import subprocess

RESOLVED = '''def format_money(minor: int, currency: str = "USD", accounting: bool = False, separator: str = ",") -> str:
    """Turn ``123456`` into ``"$1,234.56"``. Negative amounts read ``"-$5.00"``."""
    places = decimals(currency)
    whole, fraction = divmod(abs(minor), 10**places)
    symbol = SYMBOLS.get(currency, currency + " ")
    text = f"{symbol}{whole:,}".replace(",", separator)
    if places:
        text += f".{fraction:0{places}d}"
    if minor < 0:
        return f"({text})" if accounting else f"-{text}"
    return text
'''


def git(repo, *args, check=True):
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
    if check and done.returncode != 0:
        raise RuntimeError(done.stderr)
    return done


def apply(work):
    repo = work.parent / "merge-lab"
    git(repo, "merge", "-q", "--no-edit", "accounting-negatives")
    git(repo, "merge", "--no-edit", "space-separator", check=False)  # conflicts
    money = repo / "ledgerly" / "money.py"
    text = money.read_text(encoding="utf-8")
    cut = min(text.index(marker) for marker in ("<<<<<<<", "def format_money(") if marker in text)
    money.write_text(text[:cut] + RESOLVED, encoding="utf-8", newline="\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Merge space-separator: keep both the accounting style and the separator")
