"""A Claude Code hook: format a Python file after Claude Code edits it.

Claude Code runs this script after each Edit or Write (see chapter 15).
It sends details of the edit as JSON on standard input.
"""

import json
import subprocess
import sys

event = json.load(sys.stdin)
# The file Claude Code just changed, for example "app/routing.py"
path = event.get("tool_input", {}).get("file_path", "")

if path.endswith(".py"):
    subprocess.run([sys.executable, "-m", "ruff", "format", path], check=False)
