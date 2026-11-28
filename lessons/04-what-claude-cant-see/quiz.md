# Quiz 04

**1. In the first recorded run the held-out check failed. Whose mistake was it?**

<details><summary>Answer</summary>

The prompt's. The rounding rule was a team decision that was not in the
repository, so Claude had to guess, and it said so.
</details>

**2. What is the test for whether a line belongs in `CLAUDE.md`?**

<details><summary>Answer</summary>

Could Claude find it by reading the code, and would it go and look? If both
are yes, leave it out.
</details>

**3. A rule applies only to files under `src/api/`. Where does it go?**

<details><summary>Answer</summary>

`.claude/rules/api.md` with a `paths:` filter, so it loads only when Claude
works on those files.
</details>

**4. Claude keeps ignoring a line in `CLAUDE.md`. You add IMPORTANT in
capitals. Why is that the wrong fix?**

<details><summary>Answer</summary>

Emphasis makes current models over-apply a rule, and doesn't guarantee it.
Either the file is too long and the line is lost, or it is a rule with no
exceptions and belongs in a hook or a deny rule.
</details>

**5. What is the single most useful line in most `CLAUDE.md` files?**

<details><summary>Answer</summary>

The command that runs the project's check: the tests, the typecheck, the
linter.
</details>
