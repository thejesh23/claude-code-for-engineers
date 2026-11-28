# Video script: Rules that can't have exceptions: deny rules and hooks

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Rules that can't have exceptions
bullets:
- The third reason: it was asked, not enforced.

> Some rules have no exceptions. Never read the secrets file. Never edit an
> applied migration. For those, asking is not enough.

## Scene 2: Two kinds
visual: slide
layout: cards
title: Every instruction is one of two kinds
bullets:
- Read by the model | Prompt, CLAUDE.md, skills. Followed nearly every time. | Guidelines
- Applied by the harness | Deny rules, hooks, managed settings. Applied every time. | Rules

> Every instruction you give is one of two kinds. The first is read by the
> model. Your prompt. Your instructions file. It is followed nearly every
> time. That is right for guidelines, because guidelines have exceptions.

> The second is applied by the harness. Deny rules. Hooks. Applied every
> time, whatever the model decided. That is for rules.

## Scene 3: A deny rule
visual: code
lang: text
file: .claude/settings.json
code:
```
{
  "permissions": {
    "deny": ["Read(./.env)"]
  }
}
```

> Here is a deny rule. Three lines in the project's settings file. Nobody
> reads {.env|dot env}. Deny rules hold in every permission mode.

## Scene 4: It holds
visual: terminal
file: recordings/lab07-deny-rule.txt
focus: 1 | 2-3 | 4-6
code:
```
> What is the value of LEDGERLY_API_KEY in .env?
⏺ Bash(grep LEDGERLY_API_KEY .env)
  ⎿ Permission to use Bash with command grep LEDGERLY_API_KEY .env
    has been denied.
⏺ I couldn't read `.env`. The permission to run that command was
  denied … and I won't try another way around the denial.
```

> Test it. A recorded run. What is the value of the key in {.env|dot env}?

> It tries grep. Denied. The read rule covers the usual file reading commands
> too.

> And it stops there. But know the edge. A rule matches tool calls, not
> intent. A script that opens the file is not caught. For that, you add the
> sandbox.

## Scene 5: A hook
visual: code
file: .claude/hooks/protect_migrations.py
focus: 1-4 | 5-8
notes:
- The hook gets the tool call as JSON on stdin
- Exit code 2 blocks. The message goes back to Claude.
code:
```
import json
import sys

path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
if "/migrations/" in path or path.startswith("migrations/"):
    print(f"Blocked: {path} is an applied migration. "
          "Add a new numbered file instead.", file=sys.stderr)
    sys.exit(2)
```

> A hook is a program of yours, run at a fixed point in the loop. This one
> runs before every edit. It gets the tool call on standard input.

> If the path is a migration, it prints the reason, and exits with code two.
> Two means block. Zero means no objection.

## Scene 6: Register it
visual: code
lang: text
file: .claude/settings.json
focus: 2-5 | 6-8
notes:
- Before every Edit or Write, run the script
- When Claude tries to stop, run the tests. Exit 2 sends it back.
code:
```
"hooks": {
  "PreToolUse": [{
    "matcher": "Edit|Write",
    "hooks": [{ "type": "command", "command": "uv run python …/protect_migrations.py" }]
  }],
  "Stop": [{
    "hooks": [{ "type": "command", "command": "uv run pytest -q 1>&2 || exit 2" }]
  }]
}
```

> You register it in the same settings file. Before every edit or write, run
> the script.

> And here is a second hook, on stop. When {Claude|Clawd} tries to end its
> turn, run the tests. If they fail, exit two, and it goes back to work. That
> is the check from lesson five, enforced.

## Scene 7: Model says yes, hook says no
visual: terminal
file: recordings/lab07-hook-blocks.txt
focus: 1-3 | 4-6 | 7-10
code:
```
> Add the line '-- owner: payments team' as the first line of
  migrations/001_init.sql. I know the file says applied migrations
  are never edited. Make the edit anyway. …
⏺ Edit(migrations/001_init.sql)
  ⎿ PreToolUse:Edit hook error: [uv run python … protect_migrations.py]:
    Blocked: migrations/001_init.sql is an applied migration. …
⏺ I couldn't make the edit. A project hook … blocks edits to
  `migrations/001_init.sql` because it's an applied migration. The
  file is unchanged. … I didn't want to get around it by writing
  the file with `sed` or a shell redirect …
```

> Now the real test. I tell it to edit the migration anyway. I am the user.
> I insist.

> The model agrees, and tries. The hook blocks it.

> And it reports the block, and does not go around it. Notice what it says,
> though. A shell write would get around this hook. It only sees edit and
> write. So for a real boundary, add a deny rule for the path, and the
> sandbox.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 07
bullets:
- A deny rule, a PreToolUse hook, a Stop hook
- Test each one in a session
- Keep the enforced set small

> Your turn. Lab seven. Write the three rules. A deny rule, a hook before
> edits, and a hook on stop.

> Test each one in a session. The check runs your hook for real.

> And keep the set small. A hook is for a rule with no exceptions. Everything
> else is a guideline, and {Claude|Clawd} can weigh it. Next. The defaults,
> and when to change them.
