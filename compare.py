import json
import sqlite3

from agent import Agent
from holdout import HOLDOUT
from team import run_team
from tester import score

db = sqlite3.connect("history.db")
row = db.execute("SELECT team FROM runs WHERE kept = 1 "
                 "ORDER BY rowid DESC LIMIT 1").fetchone()

teams = {
    "Single agent": [Agent("coder", "You are a Python programmer. "
                                    "Reply with code only.")],
    "Evolved team": [Agent(m["name"], m["prompt"]) for m in json.loads(row[0])],
}

for label, team in teams.items():
    total = sum(score(run_team(team, h["task"]), h["tests"]) for h in HOLDOUT)
    print(f"{label}: {total / len(HOLDOUT):.2f}")
