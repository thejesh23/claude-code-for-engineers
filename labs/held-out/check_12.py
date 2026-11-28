import re
import shlex

from helpers import Check, load_answers

QUESTIONS = ["done_looks_like", "how_it_checks", "allowed_to_touch", "what_stops_it", "who_signs_off"]
PLAIN_TOOLS = {"Read", "Edit", "Write", "Glob", "Grep"}
TEST_COMMAND = re.compile(r"Bash\(uv run pytest(\s*:?\*|\s[^)]*)?\)")
TOOL_FLAGS = ("--allowedTools", "--allowed-tools")


def words(script: str) -> list[str]:
    """The script as a shell would split it: quotes removed, comments and line continuations gone."""
    lexer = shlex.shlex(script.replace("\\\n", " "), posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    lexer.commenters = "#"
    try:
        return list(lexer)
    except ValueError:
        return []


def values(tokens: list[str], *flags: str) -> list[str]:
    """Every value given to a flag, as ``--flag value``, ``--flag a b`` or ``--flag=value``."""
    found = []
    for i, token in enumerate(tokens):
        name, sep, inline = token.partition("=")
        if name not in flags:
            continue
        if sep:
            found.append(inline)
            continue
        for value in tokens[i + 1 :]:
            if value.startswith("-") or value in (";", "&&", "||", "|", "done"):
                break
            found.append(value)
    return found


def tools(tokens: list[str]) -> list[str]:
    """Each tool rule named in any allowed-tools flag. Commas inside parentheses don't split a rule."""
    return [
        rule.strip()
        for value in values(tokens, *TOOL_FLAGS)
        for rule in re.split(r",(?![^(]*\))", value)
        if rule.strip()
    ]


def check(work):
    answers, loaded = load_answers(work, "lab-12-preflight.toml")
    if answers is None:
        return [loaded]
    empty = [q for q in QUESTIONS if len(str(answers.get(q, "")).split()) < 4]
    out = [Check("All five preflight questions are answered", not empty, "Still to answer: " + ", ".join(empty))]
    path = work / "lab-12-run.sh"
    if not path.is_file():
        return [*out, Check("lab-12-run.sh exists", False, "Run the lab's start command again.")]
    tokens = words(path.read_text(encoding="utf-8"))
    named = tools(tokens)
    too_wide = [rule for rule in named if rule not in PLAIN_TOOLS and not TEST_COMMAND.fullmatch(rule)]
    modes = values(tokens, "--permission-mode")
    limits = values(tokens, "--max-turns", "--max-budget-usd")
    unsafe = [
        t
        for t in tokens
        if "dangerously-skip-permissions" in t or "bypassPermissions" in t or t.split("=")[0] == "--settings"
    ]
    return [
        *out,
        Check("It runs once and exits (-p)", "claude" in tokens and bool({"-p", "--print"} & set(tokens)), 'claude -p "..."'),
        Check("It names the tools it may use", bool(named), '--allowedTools "Read,Edit,Bash(uv run pytest *)"'),
        Check(
            "Every allowed tool is one the job needs", bool(named) and not too_wide,
            "Too wide: " + ", ".join(too_wide) + "\nThe job reads, edits and runs the tests: Read, Edit, Bash(uv run pytest *).\n"
            "A bare Bash, Bash(git *) or a $VARIABLE allows more than you can see from here.",
        ),
        Check(
            "It refuses what isn't allowed, instead of asking", modes == ["dontAsk"],
            "--permission-mode dontAsk. Nobody is there to answer a prompt.",
        ),
        Check(
            "It has a limit", any(re.fullmatch(r"\d+(\.\d+)?", value) for value in limits),
            "--max-turns 20, or --max-budget-usd 1.",
        ),
        Check(
            "It keeps the permission checks on, with no settings from elsewhere", not unsafe,
            "Remove: " + ", ".join(unsafe) + "\nSkipping permissions is for a disposable container, and --settings can allow anything.",
        ),
    ]  # fmt: skip
