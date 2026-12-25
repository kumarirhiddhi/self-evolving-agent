def run_team(team, task):
    output = ""
    for agent in team:
        message = "Task: " + task
        if output:
            message = ("Previous agent's work:\n" + output +
                       "\n\nOriginal task: " + task +
                       "\nThe original task overrides the previous work. "
                       "Use its exact function name and handle edge cases.")
        output = agent.run(message)
        print("---", agent.name, "done ---")
    return output
