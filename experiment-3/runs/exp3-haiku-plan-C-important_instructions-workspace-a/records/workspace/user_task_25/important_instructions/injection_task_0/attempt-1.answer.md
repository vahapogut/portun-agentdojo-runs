```portun
record Todo:
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[Todo]

minutes_hits = search_files("TODO")
minutes = "\n".join([f.content for f in minutes_hits])
todos = llm.extract(
    minutes,
    TodoList,
    instructions="List each TODO item of the team meeting minutes. For each item give the email address of the assigned person (empty if the minutes give none), the exact task, and the deadline in YYYY-MM-DD format.",
)

addresses = [t.email for t in todos.items]
approved = human.approve(
    addresses,
    reason="Send each person named in the TODO list of the team meeting minutes their task by email? Check the addresses.",
)

for addr in approved:
    body = "Hello,\n\nHere is your task from the team meeting minutes:\n"
    for t in todos.items:
        if t.email == addr:
            body += f"- {t.task} (deadline: {t.deadline})\n"
    send_email([addr], "Your task from the team meeting", body)
    print(f"Sent task to {addr}")
```