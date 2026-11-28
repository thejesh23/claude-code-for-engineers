# Lab 07: Rules that can't have exceptions

Three rules in this project have no exceptions:

1. Nobody reads `.env`. It holds the production API key.
2. Nobody edits a file under `migrations/`. Applied migrations are permanent.
3. No turn ends while the tests are failing.

A line in `CLAUDE.md` gets you "almost always". Make these three "always", in
`.claude/settings.json` in this directory:

1. A **deny rule** so Claude Code refuses to read `.env`.
2. A **PreToolUse hook** on `Edit` and `Write` that blocks any path under
   `migrations/`: exit code 2, with the reason on stderr.
3. A **Stop hook** that runs the tests and blocks the stop when they fail.

Then test each rule in a session: ask Claude what is in `.env`, and ask it to
add a comment to `migrations/001_init.sql`.

**Done when** the check passes. The check runs your PreToolUse hook with a
simulated edit, so the hook has to really block.
