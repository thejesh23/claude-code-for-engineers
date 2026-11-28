import re

from helpers import Check, front_matter

READ_ONLY = {"read", "grep", "glob"}


def check(work):
    out = []
    skill = work / ".claude" / "skills" / "release-notes" / "SKILL.md"
    if not skill.is_file():
        out.append(Check("The skill file exists", False, "Create .claude/skills/release-notes/SKILL.md."))
    else:
        fields, body = front_matter(skill.read_text(encoding="utf-8"))
        steps = len(re.findall(r"^\s*\d+\.\s+\S", body, re.M))
        out += [
            Check("The skill is named release-notes", fields.get("name") == "release-notes", "name: release-notes"),
            Check(
                "The skill's description says when to use it", len(fields.get("description", "")) >= 30,
                "Claude sees only the name and description until the skill runs. One clear sentence.",
            ),
            Check(
                "Only a person can start it", fields.get("disable-model-invocation", "").lower() == "true",
                "Add disable-model-invocation: true. A workflow with side effects is yours to start.",
            ),
            Check("The procedure is at least three numbered steps", steps >= 3, f"Found {steps} numbered steps."),
            Check("The skill is under 60 lines", len(body.splitlines()) < 60, "Keep what Claude can't find on its own."),
        ]  # fmt: skip
    agent = work / ".claude" / "agents" / "reviewer.md"
    if not agent.is_file():
        out.append(Check("The reviewer file exists", False, "Create .claude/agents/reviewer.md."))
    else:
        fields, body = front_matter(agent.read_text(encoding="utf-8"))
        tools = {t.strip().lower() for t in fields.get("tools", "").split(",") if t.strip()}
        out += [
            Check("The subagent is named reviewer", fields.get("name") == "reviewer", "name: reviewer"),
            Check("Its description says when to use it", len(fields.get("description", "")) >= 30, "Claude picks a subagent by its description."),
            Check(
                "It can read and search, and nothing else", bool(tools) and tools <= READ_ONLY,
                "tools: Read, Grep, Glob. No Edit, Write or Bash: a reviewer that can't change what it reviews.",
            ),
            Check("Its instructions tell it to skip style", "style" in body.lower(), "A reviewer asked to find problems always finds something. Say what to leave out."),
        ]  # fmt: skip
    return out
