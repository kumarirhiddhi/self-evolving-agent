from agent import Agent
from tasks import TASKS
from team import run_team
from tester import score

team = [Agent("coder", "You are a Python programmer. Reply with code only.")]
visible, hidden = 0, 0

for item in TASKS:
    reply = run_team(team, item["task"])
    visible += score(reply, item["visible"])
    hidden += score(reply, item["hidden"])

print(f"Single agent: visible={visible / len(TASKS):.2f} "
      f"hidden={hidden / len(TASKS):.2f}")
