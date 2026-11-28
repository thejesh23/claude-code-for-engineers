import re

from helpers import Check

FILLER = [
    "this pr aims", "this pull request aims", "comprehensive", "robust", "seamless", "leverage", "delve",
    "it's worth noting", "it is worth noting", "in conclusion", "ensures that the system", "enhance", "streamline",
]  # fmt: skip
VAGUE = {"fix bug", "bug fix", "fix", "update", "changes", "fix issue", "fix settle", "update settle"}


def check(work):
    path = work / "lab-10-pr.md"
    if not path.is_file():
        return [Check("lab-10-pr.md exists", False, "Run the lab's start command again.")]
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    title = lines[0].lstrip("# ").strip() if lines else ""
    body = "\n".join(lines[1:]).strip()
    low = body.lower()
    words = len(re.findall(r"\w+", body))
    found = [phrase for phrase in FILLER if phrase in low or phrase in title.lower()]
    return [
        Check(
            "The title says what changed, in 15 to 72 characters",
            15 <= len(title) <= 72 and title.lower().rstrip(".") not in VAGUE and "your title" not in title.lower(),
            'Say what is different after the merge, e.g. "Stop settle from listing zero-amount payments".',
        ),
        Check("The title has no full stop", not title.endswith("."), "Titles are labels, not sentences."),
        Check(
            "It describes the problem a user saw", "0.00" in body or "zero" in low,
            "Start from the report: a payment of $0.00 in the settle output.",
        ),
        Check(
            "It shows how you tested, with the command",
            bool(re.search(r"`[^`]*pytest[^`]*`", body)) or bool(re.search(r"^\s*(uv run )?pytest", body, re.M)),
            "Put the exact command in backticks so a reviewer can run it.",
        ),
        Check(
            "It links the issue", bool(re.search(r"\b(fix(e[sd])?|close[sd]?|resolve[sd]?|refs?)\s+#\d+", low)),
            'The bug report is issue #12. Add a line like "Fixes #12".',
        ),
        Check(
            "It says how AI was used", bool(re.search(r"\b(claude|ai|llm)\b", low)),
            "Many projects ask for this. One honest line: what the tool did, and what you checked yourself.",
        ),
        Check("It is 40 to 180 words", 40 <= words <= 180, f"It is {words} words. A reviewer reads dozens of these."),
        Check("No filler phrases", not found, "Cut: " + ", ".join(found) + ". Say the plain thing instead."),
    ]  # fmt: skip
