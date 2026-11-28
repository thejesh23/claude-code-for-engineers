import re

import yaml
from helpers import Check

READ_ONLY = {"read", "grep", "glob"}


def front_matter(text: str) -> tuple[dict, str]:
    """The YAML block between ``---`` lines at the top of a Markdown file, and the rest."""
    match = re.match(r"---\s*\n(.*?)\n---\s*\n?(.*)", text, re.S)
    if not match:
        return {}, text
    try:
        fields = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return {}, match.group(2)
    return (fields if isinstance(fields, dict) else {}), match.group(2)


def tool_names(value) -> set[str]:
    items = value if isinstance(value, list) else str(value or "").split(",")
    return {str(item).strip().lower() for item in items if str(item).strip()}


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
                "The skill's description says when to use it", len(str(fields.get("description") or "").strip()) >= 30,
                "Claude sees only the name and description until the skill runs. One clear sentence.",
            ),
            Check(
                "Only a person can start it", fields.get("disable-model-invocation") is True,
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
        tools = tool_names(fields.get("tools"))
        out += [
            Check("The subagent is named reviewer", fields.get("name") == "reviewer", "name: reviewer"),
            Check("Its description says when to use it", len(str(fields.get("description") or "").strip()) >= 30, "Claude picks a subagent by its description."),
            Check(
                "It can read and search, and nothing else", "read" in tools and tools <= READ_ONLY,
                "tools: Read, Grep, Glob. No Edit, Write or Bash: a reviewer that can't change what it reviews.",
            ),
            Check("Its instructions tell it to skip style", "style" in body.lower(), "A reviewer asked to find problems always finds something. Say what to leave out."),
        ]  # fmt: skip
    return out
