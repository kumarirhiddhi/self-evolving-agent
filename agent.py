from llm import ask


class Agent:
    def __init__(self, name, prompt, model=None):
        self.name = name
        self.prompt = prompt
        self.model = model

    def run(self, task):
        extra = {'model': self.model} if self.model else {}
        return ask(self.prompt, task, **extra)


if __name__ == "__main__":
    coder = Agent("coder", "You are a Python programmer. Reply with code only.")
    print(coder.run("Write a function that checks if a string is a palindrome."))
