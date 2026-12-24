from agent import Agent
from tester import score

TASK = ("Write a Python function roman_to_int(s) that converts "
        "a Roman numeral string to an integer.")

TESTS = [
    "assert roman_to_int('III') == 3",
    "assert roman_to_int('IV') == 4",
    "assert roman_to_int('IX') == 9",
    "assert roman_to_int('LVIII') == 58",
    "assert roman_to_int('MCMXCIV') == 1994",
]

coder = Agent("coder", "You are a Python programmer. Reply with code only.")
reply = coder.run(TASK)
print(reply)
print("Score:", score(reply, TESTS))
