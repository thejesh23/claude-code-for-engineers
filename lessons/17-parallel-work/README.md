# Lesson 17: Parallel work, and the merge afterwards

**Time:** 3 minute video · 35 minute lab
**Lab:** `uv run tools/lab.py start 17`

One session, one task, is how the course has worked so far. Once that is
comfortable, the obvious next step is two tasks at once. The tools make it
easy. The part that needs you is putting the results together.

## Give each session its own checkout

Two sessions editing the same files in the same directory will overwrite
each other. A git worktree is a second working directory on its own branch,
sharing the same repository.

```bash
claude --worktree fix-rounding     # or: claude -w fix-rounding
```

That creates `.claude/worktrees/fix-rounding/` on a new branch
`worktree-fix-rounding` and starts Claude there. Run it again with another
name in another terminal for a second, isolated session.

A worktree is a fresh checkout, so:

- gitignored files such as `.env` are not there. List the ones you need in
  `.worktreeinclude` at the repository root and they are copied in;
- dependencies may not be installed. Keep the install command in `CLAUDE.md`.

When you exit a session whose worktree has nothing in it, Claude Code
removes the worktree. If it holds changes, or you named the session, it asks
what to do.

## Other ways to run in parallel

| Tool | Use it for |
|---|---|
| Subagents | Splitting work inside one session (Lesson 11) |
| `claude -w NAME` | Two or three tasks of your own, side by side |
| `claude --bg`, `claude agents` | Sessions in the background, listed on one screen |
| The desktop app | The same, with a visual diff per session |
| Cloud sessions | Running somewhere other than your laptop |
| `/batch` | One mechanical change across many files: it splits the work into units, shows you the plan, and gives each unit its own worktree |

Parallel sessions multiply your output and your review load together. Two is
a good number to start with.

## What parallel work costs: the merge

Two branches that touched the same function will conflict. A conflict is
where an agent is most tempted to pick a side, because picking a side makes
the markers go away and usually keeps one branch's tests green.

"Resolved" has to mean **both changes still work, together**.

1. **Before merging**, ask what each branch changed and where they collide.
   Read both diffs. `git diff main...branch-name` shows one branch's change.
2. **At the conflict**, have Claude explain both sides before it edits.
3. **After**, run both branches' tests, and try the two features together.
   Each branch's own tests can pass while the combination is broken.
4. **Merge, don't copy.** Pasting one branch's code into another loses its
   history, and the next merge conflicts all over again.

Rebase or merge is your project's choice. The rule for conflicts is the same
either way.

## The recording

[`recordings/lab17-merge.txt`](../../recordings/lab17-merge.txt) is a run of
the lab: two branches, one clean merge, one conflict in the function both
rewrote.

Now the [exercise](exercise.md).
