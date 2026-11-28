import json
import re

import yaml
from helpers import Check, load_answers, norm

SCOPES = {"contents", "pull-requests", "issues", "id-token", "actions"}
SECRET = re.compile(r"\$\{\{\s*secrets\.\w+\s*\}\}")
SECRET_KEY = re.compile(r"(api_?key|token|secret|password)$", re.I)


def mapping(value) -> dict:
    return value if isinstance(value, dict) else {}


def workflow_checks(text: str) -> list[Check]:
    try:
        doc = mapping(yaml.safe_load(text))
    except yaml.YAMLError as error:
        return [Check("The workflow is valid YAML", False, str(error).splitlines()[0])]
    triggers = doc.get("on", doc.get(True))  # YAML reads a bare `on` as true
    events = set(triggers) if isinstance(triggers, dict | list) else {triggers}
    jobs = [job for job in mapping(doc.get("jobs")).values() if isinstance(job, dict)]
    steps = [step for job in jobs for step in (job.get("steps") or []) if isinstance(step, dict)]
    uses = [str(step.get("uses", "")) for step in steps]
    claude_jobs = [
        job
        for job in jobs
        if any(
            str(s.get("uses", "")).startswith("anthropics/claude-code-action@")
            for s in job.get("steps") or []
            if isinstance(s, dict)
        )
    ]

    literal = [
        key
        for block in [*steps, *jobs, doc]
        for section in (mapping(block.get("with")), mapping(block.get("env")))
        for key, value in section.items()
        if SECRET_KEY.search(str(key)) and not SECRET.fullmatch(str(value).strip())
    ]
    in_shell = any("secrets." in str(step.get("run", "")) for step in steps)

    granted = [job.get("permissions", doc.get("permissions")) for job in claude_jobs]
    narrow = bool(granted) and all(
        isinstance(p, dict) and p and set(p) <= SCOPES and set(map(str, p.values())) <= {"read", "write", "none"}
        for p in granted
    )

    conditions = [str(job.get("if", "")) for job in claude_jobs]
    guarded = bool(conditions) and all(
        parts and all("contains(" in part and "@claude" in part and "!" not in part for part in parts)
        for parts in ([part for part in re.split(r"\|\|", condition) if part.strip()] for condition in conditions)
    )
    return [
        Check("The workflow uses the Claude Code GitHub Action", bool(claude_jobs), "uses: anthropics/claude-code-action@v1"),
        Check(
            "The key comes from a secret, and appears nowhere else",
            "sk-ant" not in text and not literal and not in_shell and bool(SECRET.search(text)),
            "anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}, and nothing else. A key in the file is a leaked key,\n"
            "even in a comment. A secret echoed in a run: step ends up in the log.",
        ),
        Check(
            "permissions: names only the scopes the job needs", narrow,
            "Give the job a permissions: block with each scope named. Scopes this job can need: " + ", ".join(sorted(SCOPES)),
        ),
        Check(
            "It does not use pull_request_target", "pull_request_target" not in events,
            "pull_request_target runs with your secrets on code from a fork. Use issue_comment and\npull_request_review_comment.",
        ),
        Check(
            "It starts only for comments that mention @claude", guarded,
            "The job needs: if: contains(github.event.comment.body, '@claude')\n"
            "Every alternative joined with || has to mention @claude too. always() or a ! defeats it.",
        ),
        Check("It checks out the repository", any(u.startswith("actions/checkout@") for u in uses), "Claude needs a copy of the code to work in."),
    ]  # fmt: skip


def check(work):
    out = []
    path = work / ".mcp.json"
    try:
        servers = (
            mapping(mapping(json.loads(path.read_text(encoding="utf-8"))).get("mcpServers")) if path.is_file() else {}
        )
    except json.JSONDecodeError:
        servers = {}
    treasury = mapping(servers.get("treasury"))
    args = treasury.get("args") if isinstance(treasury.get("args"), list) else []
    runs = " ".join([str(treasury.get("command", "")), *map(str, args)])
    out.append(Check(
        ".mcp.json defines the treasury server", "treasury_server.py" in runs,
        "Run: claude mcp add --scope project treasury -- uv run python servers/treasury_server.py",
    ))  # fmt: skip
    answers, loaded = load_answers(work, "lab-18-answers.toml")
    if answers is None:
        out.append(loaded)
    else:
        out += [
            Check("You have the rate the tool returned", norm(answers.get("eur_rate", "")) == "1.0931", "Ask Claude for this month's EUR treasury rate and watch the tool call."),
            Check(
                "You know the tool's name for a permission rule", norm(answers.get("tool_name", "")) == "mcp__treasury__exchange_rate",
                "In a rule or in --allowedTools, an MCP tool is named mcp__<server>__<tool>.",
            ),
        ]  # fmt: skip
    workflow = work / ".github" / "workflows" / "claude.yml"
    if not workflow.is_file():
        return [*out, Check(".github/workflows/claude.yml exists", False, "Write the workflow.")]
    return [*out, *workflow_checks(workflow.read_text(encoding="utf-8"))]
