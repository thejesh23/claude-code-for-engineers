# Quiz 18

**1. When do you need an MCP server, and when is a CLI enough?**

<details><summary>Answer</summary>

A CLI Claude can run is usually the easiest way into another system. MCP is
for systems without one.
</details>

**2. What is the full name of the tool `exchange_rate` on the server `treasury`?**

<details><summary>Answer</summary>

`mcp__treasury__exchange_rate`. That is the name for permission rules and
`--allowedTools`.
</details>

**3. Where does an API key for an MCP server go?**

<details><summary>Answer</summary>

In an environment variable, referenced as `${VAR}` in `.mcp.json`. Never in
the file, which is committed.
</details>

**4. Why not trigger the Claude workflow with `pull_request_target`?**

<details><summary>Answer</summary>

It runs with your repository's secrets on code and text from a fork.
</details>

**5. A workflow lets Claude push commits. What stops a bad one reaching `main`?**

<details><summary>Answer</summary>

Branch protection: a required review by a person, which the workflow's
token cannot bypass.
</details>
