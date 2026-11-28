# Exercise 18: Lab 18, one tool and one workflow

```bash
uv run tools/lab.py start 18
cd practice/ledgerly
```

## Part 1: The tool

1. Read `servers/treasury_server.py`. What can it do? What can it not do?
2. Connect it, then look at what was written:

   ```bash
   claude mcp add --scope project treasury -- uv run python servers/treasury_server.py
   cat .mcp.json
   claude mcp list
   ```

3. Start `claude`, approve the server, and run `/mcp`.
4. Ask: "A member paid 250.00 EUR. What is that in USD at this month's
   treasury rate?" Watch for the tool call and its full name.
5. Fill in `lab-18-answers.toml`. (The lecture shows both answers. The lab
   is making the connection yourself and seeing the call happen.)
6. Now deny it. In `.claude/settings.json`, add
   `"permissions": {"deny": ["mcp__treasury__exchange_rate"]}`, restart, and
   ask again. What does Claude do
   without the tool?

## Part 2: The workflow

Write `.github/workflows/claude.yml` in `practice/ledgerly`. You may ask
Claude to draft it. Then review it against the points in the lesson
before you run the check.

```bash
uv run tools/lab.py check 18
```

**On your own repository (optional).** Move the workflow to the repository
root, add the `ANTHROPIC_API_KEY` secret, protect `main`, and comment
`@claude what does this repository do?` on an issue. `/install-github-app`
in a session sets most of this up for you.
