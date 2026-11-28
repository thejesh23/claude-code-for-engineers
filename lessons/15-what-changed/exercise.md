# Exercise 15: Check it yourself

```bash
claude --version
uv run tools/freshness.py
```

1. Is your version newer than the one this lesson names? If so, the report
   lists the releases in between.
2. In a session, ask:

   ```text
   what changed in Claude Code since version 2.1.332 that affects permission
   modes, hooks or claude -p? give me the changelog entries
   ```

   Then open the changelog and check two of the entries it quotes.
3. If the freshness report shows a changed fact, open an issue on the course
   repository with the report. That is a real contribution.
