import json
import sqlite3

from manager import design_team
from tasks import TASKS
from team import run_team
from tester import extract_code, passes, score

GENERATIONS = 5


def evaluate_team(team):
    visible, hidden, failures = [], [], []
    for item in TASKS:
        reply = run_team(team, item["task"])
        code = extract_code(reply)
        failed = [t for t in item["visible"] if not passes(code, t)]
        visible.append(1 - len(failed) / len(item["visible"]))
        hidden.append(score(reply, item["hidden"]))
        if failed:
            failures.append(item["task"] + " FAILED: " + "; ".join(failed))
    return sum(visible) / len(TASKS), sum(hidden) / len(TASKS), failures


def describe(team):
    return json.dumps([{"name": a.name, "prompt": a.prompt} for a in team])


db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS runs "
           "(generation INT, team TEXT, visible REAL, hidden REAL, kept INT)")

best_team, best_score, best_failures = None, -1, []

for generation in range(GENERATIONS):
    if best_team is None:
        request = "Design a general team for varied Python coding tasks."
    else:
        request = ("Improve this team. Change prompts, add or remove agents.\n"
                   "Team: " + describe(best_team) + "\n"
                   "Failures:\n" + "\n".join(best_failures))
    team = design_team(request)
    visible, hidden, failures = evaluate_team(team)
    kept = visible > best_score
    if kept:
        best_team, best_score, best_failures = team, visible, failures
    db.execute("INSERT INTO runs VALUES (?, ?, ?, ?, ?)",
               (generation, describe(team), visible, hidden, int(kept)))
    db.commit()
    print(f"Generation {generation}: visible={visible:.2f} "
          f"hidden={hidden:.2f} kept={kept}")
    if best_score == 1:
        break

print("Best team:", describe(best_team))
