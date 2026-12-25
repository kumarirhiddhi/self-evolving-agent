import json

from agent import Agent
from llm import ask

SYSTEM = """You design teams of AI agents that solve Python coding tasks.
Agents work one after another, each seeing the previous agent's work.
Use 1 to 3 agents.
Prompts must be general: never mention a specific task or function name. The last agent must reply with the final Python code only.
Reply in JSON like this:
{"agents": [{"name": "planner", "prompt": "You are ..."}]}"""


def design_team(task):
    for _ in range(3):
        reply = ask(SYSTEM, task, fmt="json", temperature=0.8)
        try:
            members = json.loads(reply)["agents"][:3]
            team = [Agent(str(m["name"]), str(m["prompt"])) for m in members]
        except (json.JSONDecodeError, KeyError, TypeError):
            continue
        if team:
            return team
    raise RuntimeError("Manager could not design a valid team")
