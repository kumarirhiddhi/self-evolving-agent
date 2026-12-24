import ollama

MODEL = "llama3.1:8b"


def ask(system, user, fmt=None):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        format=fmt,
        options={"temperature": 0.2},
    )
    return response["message"]["content"]
