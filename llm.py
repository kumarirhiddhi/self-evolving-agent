import time

import ollama

MODEL = "llama3.1:8b"


def _ask(system, user, fmt=None, temperature=0, model=MODEL):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        format=fmt,
        options={"temperature": temperature, "num_predict": 1500},
    )
    return response["message"]["content"]


def ask(*args, **kwargs):
    max_retries = 3
    for attempt in range(max_retries):
        try:
            return _ask(*args, **kwargs)
        except ollama.ResponseError:
            if attempt == max_retries - 1:
                raise
            print("  model did not respond, retrying...")
            time.sleep(10)


import json
import shelve

_uncached = ask


def ask(system, user, fmt=None, temperature=0, model=MODEL):
    if temperature:
        return _uncached(system, user, fmt, temperature, model)
    key = json.dumps([system, user, fmt, model])
    with shelve.open(".cache") as cache:
        if key not in cache:
            cache[key] = _uncached(system, user, fmt, temperature, model)
        return cache[key]
