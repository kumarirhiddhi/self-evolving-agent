import json
import sqlite3
import subprocess
import sys

from agent import Agent
from team import run_team
from tester import SANDBOX, extract_code

args = [a for a in sys.argv[1:] if a != "--team"]
if not args:
    sys.exit('Usage: agent "task" ["assert example"] [--team]')
task = args[0]
example = args[1] if len(args) > 1 else None

team = [Agent("coder", "You are a Python programmer. Reply with code only.")]
if "--team" in sys.argv:
    db = sqlite3.connect("history.db")
    row = db.execute("SELECT team FROM runs WHERE kept = 1 "
                     "ORDER BY rowid DESC LIMIT 1").fetchone()
    team = [Agent(m["name"], m["prompt"]) for m in json.loads(row[0])]

code = extract_code(run_team(team, task))
fixer = Agent("fixer", "You fix Python code. Reply with the full corrected "
                       "code only.", model="qwen2.5-coder:7b")

for attempt in range(3 if example else 0):
    try:
        result = subprocess.run(
            ["sandbox-exec", "-p", SANDBOX, sys.executable, "-I", "-B",
             "-c", code + "\n\n" + example],
            capture_output=True, text=True, timeout=10)
        error = None if result.returncode == 0 else result.stderr[-600:]
    except subprocess.TimeoutExpired:
        error = "The code timed out."
    if error is None:
        print("Example test passed")
        break
    if attempt == 2:
        print("Example test still fails")
        break
    code = extract_code(fixer.run(
        "Task: " + task + "\n\nCode:\n" + code + "\n\nThis test failed: "
        + example + "\nError:\n" + error))

print("\n" + code)
