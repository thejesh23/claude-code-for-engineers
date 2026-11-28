# Lab 18: Connect a tool, and put Claude in CI

Two connections, both small, both real.

## Part 1: A tool Claude can call

Ledgerly converts currencies with rates that finance publishes each month.
They live in the treasury system, not in this repository. `servers/` has a
tiny MCP server that stands in for it, with one tool: `exchange_rate`.

1. Read `servers/treasury_server.py`. It is 70 lines. You should know what a
   server does before you connect it.
2. Connect it for this project:

   ```bash
   claude mcp add --scope project treasury -- uv run python servers/treasury_server.py
   ```

   That writes `.mcp.json`, a file you commit so the team gets the same tool.
3. Start `claude`, approve the server when asked, and check `/mcp`.
4. Ask: "A member paid 250.00 EUR. What is that in USD at this month's
   treasury rate?" Watch for the tool call.
5. Write the rate, and the tool's name as you would put it in a permission
   rule, in `lab-18-answers.toml`.

## Part 2: A workflow that answers `@claude`

Write `.github/workflows/claude.yml` here (in a real repository it lives at
the repository root). It should run the Claude Code GitHub Action when a
comment on an issue or pull request mentions `@claude`.

It will run on other people's text, with a token that can write to your
repository. So:

- the API key comes from a secret, never from the file;
- `permissions:` lists only what the job needs;
- it does **not** use `pull_request_target`;
- it starts only for comments that mention `@claude`.

**Done when** the check passes. It reads the two files and your answers.
