# Self-Evolving Agent Team

A manager LLM designs a team of agents for Python coding tasks, tests it,
and keeps a new design only if it scores higher. Runs locally and free
with Ollama (llama3.1:8b).

## How it works

1. The manager designs a team of up to 3 agents.
2. The agents work one after another.
3. Their code is run against tests in a macOS sandbox.
4. The manager sees the failures and proposes a new team.

## Results

Latest run: 6 fresh tasks. Each setup saw one example test for repair and
was scored on the other three. Fixer model: qwen2.5-coder:7b.

| Setup | No repair | With repair |
|---|---|---|
| Single agent | 0.83 | 1.00 |
| Evolved team | 0.78 | 0.78 |

The evolved team did not beat a single agent. An earlier 4-task run
favoured the team with repair (0.75 vs 0.67), but that did not hold here.
These are small task sets, so treat this as an early finding.

## What I learned

- More agents did not mean better code on these tasks.
- Error feedback helped the single agent in this run.
- Later agents can drift from the task, for example by renaming a function.
- A small early win needs checking on fresh tasks.

## Run it (macOS)

~~~
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.1:8b
ollama pull qwen2.5-coder:7b
python3 evolve.py
python3 compare.py
~~~
