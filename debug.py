import json
import sqlite3
import subprocess
import sys

from agent import Agent
from holdout import HOLDOUT
from team import run_team
from tester import SANDBOX, extract_code

db = sqlite3.connect("history.db")
row = db.execute("SELECT team FROM runs WHERE kept = 1 "
                 "ORDER BY rowid DESC LIMIT 1").fetchone()
team = [Agent(m["name"], m["prompt"]) for m in json.loads(row[0])]

for item in HOLDOUT[:2]:
    reply = run_team(team, item["task"])
    code = extract_code(reply)
    print("=== FINAL REPLY ===")
    print(reply)
    result = subprocess.run(
        ["sandbox-exec", "-p", SANDBOX, sys.executable, "-I", "-B", "-c",
         code + "\n\n" + item["tests"][0]],
        capture_output=True, text=True, timeout=10)
    print("=== ERROR ===")
    print(result.stderr[-600:] or "first test passed")
