from llm import ask


class Agent:
    def __init__(self, name, prompt):
        self.name = name
        self.prompt = prompt

    def run(self, task):
        return ask(self.prompt, task)


if __name__ == "__main__":
    coder = Agent("coder", "You are a Python programmer. Reply with code only.")
    print(coder.run("Write a function that checks if a string is a palindrome."))
