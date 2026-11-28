# Quiz 03

**1. Why ask for "file and line" in an answer?**

<details><summary>Answer</summary>

It makes the answer checkable in seconds. You open the line and see whether
the claim holds.
</details>

**2. A docstring says "Balances are always in USD". Claude repeats it. What
do you do?**

<details><summary>Answer</summary>

Treat it as a claim. Ask Claude to confirm against the code, or look at what
the code does with the currency argument.
</details>

**3. A search for `import export_v1` finds nothing. Is the file unused?**

<details><summary>Answer</summary>

Not necessarily. It can be loaded by name at run time, as it is here with
`importlib.import_module`. Search for the bare name and for dynamic imports,
or delete it on a branch and run the tests.
</details>

**4. What does plan mode block?**

<details><summary>Answer</summary>

Edits. Claude can read and explore, and proposes a plan. Nothing changes
until you approve it.
</details>
