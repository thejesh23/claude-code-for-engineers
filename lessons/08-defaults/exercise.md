# Exercise 08: Lab 08, pick the setting

```bash
uv run tools/lab.py start 08
```

Ten situations are in `practice/ledgerly/lab-08-choices.toml`. Pick the
permission mode, the effort level or the move that fits each.

If you are unsure, don't guess. In a session, ask:

```text
where do the Claude Code docs say which permission mode fits a CI job
with an exact allowlist? give me the page
```

Then read that page.

```bash
uv run tools/lab.py check 08
```

**In a real session, try:**

1. `Shift+Tab` a few times and read the mode indicator.
2. `/usage` after a lab: what took the most?
3. `/effort high`, the same question as before, and compare the answer and
   the wait.
4. `/context` to see what is loaded before you have typed anything.
