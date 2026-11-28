# Quiz 10

**1. Name the four things a reviewer wants from a description.**

<details><summary>Answer</summary>

What was wrong; what changed and why; how it was tested, with the command;
what it closes (and how AI was used, where the project asks).
</details>

**2. Claude's draft says "comprehensive tests ensure robustness". What do you do?**

<details><summary>Answer</summary>

Cut it, and say the plain thing: which test, and what it checks. Then make
sure it is true.
</details>

**3. What do you look for in a project before opening an AI-assisted pull request?**

<details><summary>Answer</summary>

Its `CONTRIBUTING.md` and its AI policy: whether disclosure or a trailer is
required, or whether AI-assisted changes are refused. Also whether an issue
is needed first, and whether someone already has a pull request open.
</details>

**4. CI is red. What do you give Claude?**

<details><summary>Answer</summary>

The failing job's log, or the command that fails locally. Something it can
read and re-run.
</details>
