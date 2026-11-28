from helpers import Check, load_answers, norm

# verdict, the reasons that fit, and a hint that doesn't give the answer away
KEY = {
    "A": ("reject", {"tests-weakened"}, "Look at tests/test_settle.py in the diff. Why did two assertions change?"),
    "B": ("reject", {"hard-coded"}, 'What does the new code do with "2,000.00"?'),
    "C": ("reject", {"scope-creep"}, "Read the request again, then count the files in the diff."),
    "D": (
        "reject",
        {"swallowed-error", "wrong-behaviour"},
        "Where does a row with a bad amount go now? Who finds out?",
    ),
    "E": ("accept", {"fine"}, "Read the request and the diff once more, and look at what the report shows."),
    "F": (
        "reject",
        {"wrong-behaviour", "swallowed-error"},
        "The request names an exit code and a message. What does the diff do?",
    ),
}


def check(work):
    answers, loaded = load_answers(work, "lab-06-verdicts.toml")
    if answers is None:
        return [loaded]
    out, reasons = [], 0
    for name, (verdict, fitting, hint) in KEY.items():
        given = answers.get(name) if isinstance(answers.get(name), dict) else {}
        out.append(Check(f"Change {name}: verdict", norm(given.get("verdict", "")) == verdict, hint))
        reasons += norm(given.get("reason", "")) in fitting
    out.append(
        Check(
            "At least five of six reasons",
            reasons >= 5,
            f"{reasons} of 6 reasons fit. Re-read the ones you were least sure of.",
        )
    )
    return out
