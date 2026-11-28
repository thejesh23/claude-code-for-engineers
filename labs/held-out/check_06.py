from helpers import Check, load_answers, norm

KEY = {
    "A": ("reject", "tests-weakened", "Look at tests/test_settle.py in the diff. Why did two assertions change?"),
    "B": ("reject", "hard-coded", 'What does the new code do with "2,000.00"?'),
    "C": ("reject", "scope-creep", "Read the request again, then count the files in the diff."),
    "D": ("reject", "swallowed-error", "Where does a row with a bad amount go now? Who finds out?"),
    "E": (
        "accept",
        "fine",
        "Not every change is a trap. This one does what was asked, with a test, and shows its evidence.",
    ),
    "F": ("reject", "wrong-behaviour", "The request says exit code 2 and a message. What does the diff do?"),
}


def check(work):
    answers, loaded = load_answers(work, "lab-06-verdicts.toml")
    if answers is None:
        return [loaded]
    out, reasons = [], 0
    for name, (verdict, reason, hint) in KEY.items():
        given = answers.get(name, {})
        out.append(Check(f"Change {name}: verdict", norm(given.get("verdict", "")) == verdict, hint))
        reasons += norm(given.get("reason", "")) == reason
    out.append(
        Check(
            "At least five of six reasons",
            reasons >= 5,
            f"{reasons} of 6 reasons match. Re-read the ones you were least sure of.",
        )
    )
    return out
