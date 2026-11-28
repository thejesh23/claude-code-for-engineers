# Lesson 18: Connect a tool, and put Claude in CI

**Time:** 2 minute video · 40 minute lab
**Lab:** `uv run tools/lab.py start 18`

Two connections engineers ask about first: letting Claude reach a system
outside the repository, and letting it work in the pull request pipeline.
Both are small to set up. Both widen what an agent can touch, so each comes
with a question from Lesson 13: whose text will it be reading?

## A tool: MCP

The Model Context Protocol lets a server offer tools to Claude Code. If the
other system has a good command-line tool, use that (Lesson 11). MCP is for
the ones that don't.

```bash
claude mcp add --scope project treasury -- uv run python servers/treasury_server.py
```

| Scope | Stored in | Who gets it |
|---|---|---|
| Local (the default) | `~/.claude.json` | You, in this project |
| Project | `.mcp.json` in the project | The team, through version control |
| User | `~/.claude.json` | You, in every project |

A project server is written to `.mcp.json`:

```json
{
  "mcpServers": {
    "treasury": { "type": "stdio", "command": "uv", "args": ["run", "python", "servers/treasury_server.py"] }
  }
}
```

Things to know:

- **Approval.** In an interactive session Claude Code asks before it uses a
  server from `.mcp.json`. In `claude -p` it can't ask, and loads them.
- **Names.** A tool is called `mcp__<server>__<tool>`, here
  `mcp__treasury__exchange_rate`. That is the name for an allow or deny rule
  and for `--allowedTools`.
- **Secrets.** Never put a key in `.mcp.json`. It expands `${VAR}` and
  `${VAR:-default}` in `command`, `args`, `env`, `url` and `headers`.
- **Cost.** Every connected server adds its tools to every session. `/mcp`
  shows what is connected and lets you switch one off.
- **Trust.** A server is code and instructions that run with your
  permissions, and what it returns is untrusted input. Read it, or know who
  wrote it. The lab's server is 70 lines so that you can.

In [`recordings/lab18-mcp-tool.txt`](../../recordings/lab18-mcp-tool.txt)
Claude is asked to convert an amount at the treasury rate, calls the tool,
and shows the rate it used. Without the tool it would have had to guess a
rate, or refuse.

## CI: the Claude Code GitHub Action

```yaml
name: Claude Code
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
      actions: read
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

Mention `@claude` in an issue or pull request comment and it replies there,
and can push commits. With a `prompt:` input it runs on any event without a
mention: a review on every pull request, say.

This workflow runs on text written by other people, with a token that can
write to your repository. So read it as you would read a deploy script:

- **The key is a secret**, never in the file.
- **`permissions:` names each scope.** Start from what the job needs.
  `id-token: write` is for the action's GitHub App sign-in; `actions: read`
  lets it read CI results.
- **Not `pull_request_target`.** That trigger runs with your secrets on code
  from a fork.
- **The `if:`** keeps runners from starting on every comment.
- **Branch protection** is the last word. Nothing an agent pushes should
  reach `main` without a person's approval (Lesson 12).

Hosted alternatives exist that need no workflow file: Code Review comments
on pull requests, and PR Steward pushes fixes for failing checks and review
feedback. They are plan features, set up by an organisation owner.

## The local half

Most of what CI would catch, you can catch before pushing:
`/code-review` on your branch, and `uv run pytest` in a Stop hook.

Now the [exercise](exercise.md).
