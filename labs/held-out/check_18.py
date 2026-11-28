import json
import re

from helpers import Check, load_answers, norm


def check(work):
    out = []
    path = work / ".mcp.json"
    servers = {}
    if path.is_file():
        try:
            servers = json.loads(path.read_text(encoding="utf-8")).get("mcpServers", {})
        except json.JSONDecodeError:
            servers = {}
    treasury = servers.get("treasury", {})
    runs = " ".join([str(treasury.get("command", "")), *map(str, treasury.get("args", []))])
    out.append(Check(
        ".mcp.json defines the treasury server", "treasury_server.py" in runs,
        "Run: claude mcp add --scope project treasury -- python3 servers/treasury_server.py",
    ))  # fmt: skip
    answers, loaded = load_answers(work, "lab-18-answers.toml")
    if answers is None:
        out.append(loaded)
    else:
        out += [
            Check("You have the rate the tool returned", norm(answers.get("eur_rate", "")) == "1.0931", "Ask Claude for this month's EUR treasury rate and watch the tool call."),
            Check(
                "You know the tool's full name", norm(answers.get("tool_name", "")) == "mcp__treasury__exchange_rate",
                "MCP tools are named mcp__<server>__<tool>. That is the name you allow or deny in a permission rule.",
            ),
        ]  # fmt: skip
    workflow = work / ".github" / "workflows" / "claude.yml"
    if not workflow.is_file():
        return [*out, Check(".github/workflows/claude.yml exists", False, "Write the workflow.")]
    text = "\n".join(
        line for line in workflow.read_text(encoding="utf-8").splitlines() if not line.lstrip().startswith("#")
    )
    return [
        *out,
        Check("The workflow uses the Claude Code GitHub Action", bool(re.search(r"uses:\s*anthropics/claude-code-action@\S+", text)), "uses: anthropics/claude-code-action@v1"),
        Check(
            "The key comes from a secret", bool(re.search(r"\$\{\{\s*secrets\.\w+\s*\}\}", text)) and "sk-ant" not in text,
            "anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}. A key in a file is a leaked key.",
        ),
        Check(
            "permissions: lists only what the job needs", bool(re.search(r"^\s*permissions:\s*$", text, re.M)) and "write-all" not in text,
            "Add a permissions: block with each scope named. No write-all.",
        ),
        Check(
            "It does not use pull_request_target", "pull_request_target" not in text,
            "pull_request_target runs with your secrets on code from a fork. Use issue_comment and\npull_request_review_comment.",
        ),
        Check(
            "It starts only for comments that mention @claude", bool(re.search(r"if:.*@claude", text)),
            "if: contains(github.event.comment.body, '@claude')",
        ),
        Check("It checks out the repository", bool(re.search(r"uses:\s*actions/checkout@\S+", text)), "Claude needs a copy of the code to work in."),
    ]  # fmt: skip
