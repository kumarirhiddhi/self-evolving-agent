from manager import design_team
from team import run_team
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

team = design_team(TASK)
for agent in team:
    print(agent.name, ":", agent.prompt)

reply = run_team(team, TASK)
print(reply)
print("Score:", score(reply, TESTS))
