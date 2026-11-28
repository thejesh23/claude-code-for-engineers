# Video script: Connect a tool, and put Claude in CI

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Connect a tool, and put Claude in CI
bullets:
- Two connections. One question for each: whose text will it read?

> Two connections engineers ask about first. A system outside the
> repository. And the pull request pipeline. Both are quick to set up. Both
> widen what an agent can touch.

## Scene 2: Read it first
visual: code
file: servers/treasury_server.py
focus: 1 | 3-6
notes:
- The finance team's rates. They are not in the repository.
- One tool. It looks up a rate, and that is all it can do.
code:
```
RATES = {"EUR": "1.0931", "GBP": "1.2714", "INR": "0.01187"}

TOOL = {
    "name": "exchange_rate",
    "description": "The finance team's official exchange rate …",
}
```

> Finance publishes exchange rates every month. They live in another system.
> For the lab, a tiny server stands in for it. Seventy lines.

> It offers one tool. Exchange rate. Read a server before you connect it. It
> runs with your permissions, and what it returns goes straight to the
> model.

## Scene 3: Connect it
visual: terminal
focus: 1-2 | 3-17 | 18-19
code:
```
$ claude mcp add --scope project treasury -- uv run python \
    servers/treasury_server.py
$ cat .mcp.json
{
  "mcpServers": {
    "treasury": {
      "type": "stdio",
      "command": "uv",
      "args": [
        "run",
        "python",
        "servers/treasury_server.py"
      ],
      "env": {}
    }
  }
}
$ claude mcp list
treasury: uv run python servers/treasury_server.py - ⏸ Pending approval (run `claude` to approve)
```

> One command connects it. Scope project means the whole team gets it.

> It writes a small file that you commit. Never put a key in this file. It
> can read keys from environment variables.

> And look at the state. Pending approval. In a session, you are asked
> before a project's server is used. A scripted run cannot ask, and loads
> it. So review that file like code.

## Scene 4: The tool call
visual: terminal
file: recordings/lab18-mcp-tool.txt
focus: 1-3 | 4-5 | 6
code:
```
> A member paid 250.00 EUR. What is that in USD at this month's
  treasury rate? Use the treasury tool, and show me the rate you
  used. …
⏺ mcp__treasury__exchange_rate(currency=EUR)
  ⎿ 1 EUR = 1.0931 USD (treasury rate for 2026-11)
⏺ 250.00 × 1.0931 = 273.275, which rounds to **273.28 USD**.
```

> A recorded run. Convert an amount at this month's treasury rate.

> There is the call. Notice the name. M C P, the server, the tool. That full
> name is what you allow or deny in a permission rule.

> And the answer, with the rate it used. Without the tool, it would have to
> guess a rate.

## Scene 5: The workflow
visual: code
lang: text
file: .github/workflows/claude.yml
focus: 1-3 | 5 | 6-9 | 10-12
notes:
- Runs when someone comments
- Only for comments that mention @claude
- Each permission is named. Start from what the job needs.
- The key is a secret. Never in the file.
code:
```
on:
  issue_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    permissions:
      contents: write
      pull-requests: write
      id-token: write
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

> Now the pipeline. This is the heart of a workflow that answers when
> someone mentions {@claude|at Clawd} in a comment. It runs on comments.

> Only the ones that mention it.

> It names each permission. This job can write to your repository, so start
> from what it needs.

> And the key comes from a secret.

## Scene 6: Read it like a deploy script
visual: slide
title: It runs on other people's text
bullets:
- The key is a secret
- Permissions are listed, one by one
- Never pull_request_target
- A person approves the merge

> This workflow runs on text that strangers write, with a token that can
> push. So read it like a deploy script. The key is a secret.

> Permissions are listed, one by one.

> Never use pull request target. That trigger runs with your secrets, on
> code from a fork.

> And a person approves the merge. Branch protection is the last word.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 18
bullets:
- Read the server, then connect it
- Find the tool's full name
- Write the workflow, and review it against the four points

> Your turn. Lab eighteen. Read the server, then connect it.

> Find the tool's full name, and then try denying it.

> Write the workflow, and review it against those four points. Next. Letting
> go of the checks. The capstone.
