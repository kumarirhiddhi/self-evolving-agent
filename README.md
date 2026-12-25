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

| Test | Single agent | Evolved team |
|---|---|---|
| Unseen set 1 (before handoff fix) | 1.00 | 0.38 |
| Unseen set 2 (new run, after fix) | 1.00 | 1.00 |

So far the team has not beaten a single agent. These are small task sets,
so this is an early finding, not a general conclusion.

## What I learned

- A later agent renamed a required function, so all tests for it failed.
- The manager wrote prompts that named the training tasks. I added a rule
  against this, which I have not re-tested yet.

## Run it (macOS)

~~~
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.1:8b
python3 evolve.py
python3 compare.py
~~~
