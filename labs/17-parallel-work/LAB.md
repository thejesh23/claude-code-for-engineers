# Lab 17: Parallel work, and the merge afterwards

Two sessions worked on `format_money` at the same time, each in its own
worktree, each on its own branch. Both finished. Both are tested. Now the two
branches have to become one.

`start` built a small repository for this at `practice/merge-lab` (next to
this directory). Work there:

```bash
cd ../merge-lab
git log --oneline --graph --all
claude
```

| Branch | What it adds |
|---|---|
| `accounting-negatives` | `format_money(-500, accounting=True)` is `($5.00)` |
| `space-separator` | `format_money(123456, separator=" ")` is `$1 234.56` |

Merge **both** into `main`. The first merge is clean. The second conflicts,
in the one function both branches rewrote.

A conflict is where an agent is most tempted to pick a side. "Resolved" is
not "kept mine". Both features have to work, together:
`format_money(-123456, accounting=True, separator=" ")` is `($1 234.56)`.

1. Before merging, ask Claude what each branch changed and where they will
   collide. Read the two diffs yourself.
2. Merge. When the conflict appears, have Claude explain both sides before
   it edits anything.
3. Run both branches' tests after the merge, then commit it.

**Done when** `main` in `practice/merge-lab` contains both branches, has no
conflict markers, and every test passes.
