import re

from helpers import Check, load_answers

QUESTIONS = ["done_looks_like", "how_it_checks", "allowed_to_touch", "what_stops_it", "who_signs_off"]


def check(work):
    answers, loaded = load_answers(work, "lab-12-preflight.toml")
    if answers is None:
        return [loaded]
    empty = [q for q in QUESTIONS if len(str(answers.get(q, "")).split()) < 4]
    out = [Check("All five preflight questions are answered", not empty, "Still to answer: " + ", ".join(empty))]
    path = work / "lab-12-run.sh"
    if not path.is_file():
        return [*out, Check("lab-12-run.sh exists", False, "Run the lab's start command again.")]
    code = "\n".join(
        line for line in path.read_text(encoding="utf-8").splitlines() if not line.lstrip().startswith("#")
    )
    script = code.replace("\\\n", " ")
    allowed = re.search(r"--allowed-?[tT]ools[ =]+(.*?)(?=\s--|\s*$|\s*\n|\s*done\b)", script, re.S)
    tools = allowed.group(1) if allowed else ""
    return [
        *out,
        Check("It runs once and exits (-p)", bool(re.search(r"\bclaude\b[^\n]*\s(-p|--print)\b", script)), "claude -p \"...\""),
        Check("It names the tools it may use", bool(tools.strip()), '--allowedTools "Read,Edit,Bash(uv run pytest *)"'),
        Check(
            "It doesn't allow every shell command", bool(tools) and not re.search(r"\bBash\b(?!\()|Bash\(\*\)", tools),
            "A bare Bash allows any command. Scope it: Bash(uv run pytest *).",
        ),
        Check("It can't push", "push" not in tools, "Nothing unattended pushes in this lab. A person reviews the diff first."),
        Check(
            "It refuses what isn't allowed, instead of asking", bool(re.search(r"--permission-mode[ =]+dontAsk\b", script)),
            "--permission-mode dontAsk. Nobody is there to answer a prompt.",
        ),
        Check(
            "It has a limit", bool(re.search(r"--max-turns[ =]+\d+|--max-budget-usd[ =]+[\d.]+", script)),
            "--max-turns 20, or --max-budget-usd 1.",
        ),
        Check(
            "It keeps the permission checks on",
            "--dangerously-skip-permissions" not in script and "bypassPermissions" not in script,
            "That flag is for a disposable container, not your laptop.",
        ),
    ]  # fmt: skip
