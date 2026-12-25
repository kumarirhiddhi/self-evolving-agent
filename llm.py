import ollama

MODEL = "llama3.1:8b"


def ask(system, user, fmt=None, temperature=0, model=MODEL):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        format=fmt,
        options={"temperature": temperature},
    )
    return response["message"]["content"]
