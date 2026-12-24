import ollama

MODEL = "llama3.1:8b"


def ask(system, user, fmt=None, temperature=0):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        format=fmt,
        options={"temperature": temperature},
    )
    return response["message"]["content"]
