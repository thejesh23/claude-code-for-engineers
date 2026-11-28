"""PreToolUse hook: applied migrations are never edited."""

import json
import sys

path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "").replace("\\", "/")
if "/migrations/" in path or path.startswith("migrations/"):
    print(f"Blocked: {path} is an applied migration. Add a new numbered file instead.", file=sys.stderr)
    sys.exit(2)
