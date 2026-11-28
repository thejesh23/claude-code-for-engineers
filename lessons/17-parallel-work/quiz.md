# Quiz 17

**1. Why does each parallel session need its own worktree?**

<details><summary>Answer</summary>

Two sessions editing the same files in one directory overwrite each other.
A worktree gives each its own files and branch.
</details>

**2. A fresh worktree is missing your `.env`. Why, and what fixes it?**

<details><summary>Answer</summary>

It is a new checkout, and gitignored files aren't in git. List them in
`.worktreeinclude` and Claude Code copies them into each worktree it makes.
</details>

**3. After a conflict is resolved, each branch's own tests pass. Are you done?**

<details><summary>Answer</summary>

No. Try the two changes together. Tests written on separate branches can't
cover the combination.
</details>

**4. Why merge the branch instead of copying its code across?**

<details><summary>Answer</summary>

Copying loses the branch's history. Git doesn't know the change is in, so
the next merge conflicts again.
</details>

**5. What does running more sessions in parallel also multiply?**

<details><summary>Answer</summary>

Your review load, and your token use.
</details>
