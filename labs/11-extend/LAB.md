# Lab 11: A skill and a subagent that earn their place

Add two things to this project, and only these two.

**1. A skill for a team procedure.** Ledgerly's release notes have rules that
are in nobody's code: user-facing changes only, one line each, money examples
in minor units. Write `.claude/skills/release-notes/SKILL.md`:

- `name` and a `description` that says when to use it;
- `disable-model-invocation: true`, because a release is something a person
  starts, with `/release-notes`;
- the procedure as numbered steps.

**2. A reviewer that cannot edit.** Write `.claude/agents/reviewer.md`: a
subagent with `tools: Read, Grep, Glob` and nothing else. The limit is
enforced by Claude Code, not requested in a prompt. Tell it to compare a change
with its request, to report only what affects correctness, and to skip style.

Try both: type `/release-notes`, and ask Claude to
`have the reviewer check review/D.diff against review/D.task.md`. The
`review/` folder is Lab 06's:
`uv run tools/lab.py start 06 --files-only` copies it here.

**Done when** the check passes.
