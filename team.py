def run_team(team, task):
    output = ""
    for agent in team:
        message = "Task: " + task
        if output:
            message += "\n\nPrevious agent's work:\n" + output
        output = agent.run(message)
        print("---", agent.name, "done ---")
    return output
