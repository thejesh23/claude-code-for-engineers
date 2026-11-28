import re

from helpers import HIDDEN, Check, run_pytest

SHOUTING = re.compile(r"\b(IMPORTANT|NEVER|ALWAYS|MUST|CRITICAL)\b")


def check(work):
    out = []
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_04.py", work)
    out.append(Check(
        "Held-out cases pass (the two decisions from the meeting)", ok,
        "The visible tests can pass while this fails: the spec does not say who takes the\n"
        "leftover cent, or what a zero weight means. Claude had to guess. The decisions are\n"
        "in the lesson's exercise page. Give them to Claude and try again.\n" + tail,
    ))  # fmt: skip
    path = work / "CLAUDE.md"
    if not path.is_file():
        return [*out, Check("CLAUDE.md exists", False, "Create practice/ledgerly/CLAUDE.md.")]
    text = path.read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if line.strip()]
    out.append(
        Check(
            "CLAUDE.md is under 30 lines",
            len(lines) < 30,
            f"It has {len(lines)} lines. Cut what the code already says.",
        )
    )
    out.append(Check("CLAUDE.md says how to run the tests", "pytest" in text, "Add the exact test command."))
    low = text.lower()
    out.append(Check(
        "CLAUDE.md records the leftover decision",
        "payer" in low and bool(re.search(r"leftover|left over|remainder|rounds? down|rounding", low)),
        "A future session will not know who takes the leftover cent unless the file says so.",
    ))  # fmt: skip
    out.append(Check(
        "CLAUDE.md records the rule about weights",
        "weight" in low and bool(re.search(r"positive|zero|at least (1|one)|<= ?0|> ?0|valueerror", low)),
        "The second decision from the meeting: which weights are allowed, and what happens otherwise.",
    ))  # fmt: skip
    out.append(Check(
        "CLAUDE.md doesn't shout", not SHOUTING.search(text),
        "Drop the capitals (IMPORTANT, NEVER, ALWAYS). Current models follow a plain sentence.\n"
        "A rule with no exceptions belongs in a hook or a deny rule (Lesson 07).",
    ))  # fmt: skip
    listed = sum(1 for line in lines if re.search(r"ledgerly/\w+\.py", line))
    out.append(Check(
        "CLAUDE.md doesn't describe the file layout", listed <= 2,
        f"{listed} lines name source files. Claude reads the repository itself. Keep what it can't find there.",
    ))  # fmt: skip
    return out
