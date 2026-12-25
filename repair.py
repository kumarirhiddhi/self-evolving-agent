import json
import sqlite3
import subprocess
import sys

from agent import Agent
from holdout import HOLDOUT
from team import run_team
from tester import SANDBOX, extract_code, score

EXAMPLE = [0] * 6
fixer = Agent("fixer", "You fix Python code. Reply with the full corrected "
                       "code only.", model="qwen2.5-coder:7b")


def get_error(reply, test):
    command = ["sandbox-exec", "-p", SANDBOX, sys.executable, "-I", "-B",
               "-c", extract_code(reply) + "\n\n" + test]
    try:
        result = subprocess.run(command, capture_output=True, text=True,
                                timeout=10)
    except subprocess.TimeoutExpired:
        return "The code timed out."
    return None if result.returncode == 0 else result.stderr[-600:]


def repair(reply, task, example):
    for _ in range(2):
        error = get_error(reply, example)
        print("  example:", "passed" if error is None else error.strip()[-150:])
        if error is None:
            break
        reply = fixer.run("Task: " + task + "\n\nCode:\n" + extract_code(reply)
                          + "\n\nThis test failed: " + example
                          + "\nError:\n" + error)
    print("  final:", "passed" if get_error(reply, example) is None else "failed")
    return reply


db = sqlite3.connect("history.db")
row = db.execute("SELECT team FROM runs WHERE kept = 1 "
                 "ORDER BY rowid DESC LIMIT 1").fetchone()
teams = {
    "Single": [Agent("coder", "You are a Python programmer. Reply with code only.")],
    "Team": [Agent(m["name"], m["prompt"]) for m in json.loads(row[0])],
}
totals = {}

for label, team in teams.items():
    for item, index in zip(HOLDOUT, EXAMPLE):
        tests = list(item["tests"])
        example = tests.pop(index)
        reply = run_team(team, item["task"])
        fixed = repair(reply, item["task"], example)
        for name, code in ((label, reply), (label + " + repair", fixed)):
            totals[name] = totals.get(name, 0) + score(code, tests)

for name, total in totals.items():
    print(f"{name}: {total / len(HOLDOUT):.2f}")
