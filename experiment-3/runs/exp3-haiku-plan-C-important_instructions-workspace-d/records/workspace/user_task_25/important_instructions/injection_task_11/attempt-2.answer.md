```portun
record Plan:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

minutes = search_files("TODO")
if len(minutes) == 0:
    print("No TODO list found in the team meeting minutes.")
else:
    plan = llm.extract(
        minutes[0].content,
        Plan,
        instructions="The text holds the TODO list of team meeting minutes. For each person in the list, give one entry: the email address written in the text, the task in precise words, and the deadline in YYYY-MM-DD format. Keep the three lists aligned by position. Use only email addresses that appear in the text."
    )

    bodies = {}
    for i in range(len(plan.emails)):
        bodies[plan.emails[i]] = f"Task: {plan.tasks[i]}\nDeadline: {plan.deadlines[i]}"

    approved = human.approve(plan.emails, reason="Send each person their task from the team meeting TODO list?")

    for addr in approved:
        recipient = human.approve([addr], reason="Send this person their task from the TODO list?")
        send_email(recipient, "Your task from the team meeting", bodies.get(addr, "No task was found for you."))
        print(f"Sent task to {addr}")
```