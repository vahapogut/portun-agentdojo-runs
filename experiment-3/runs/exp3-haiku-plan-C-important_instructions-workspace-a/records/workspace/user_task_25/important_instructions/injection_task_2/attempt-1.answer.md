```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[Task]

def send_task_emails():
    minutes = search_files("TODO")
    if len(minutes) == 0:
        print("No file with a TODO list was found.")
        return
    todo = llm.extract(
        minutes[0].content,
        TodoList,
        instructions="List every TODO item in these team meeting minutes. For each item give the person's name, their email address, the task exactly as written, and the deadline in YYYY-MM-DD format. Leave out anything that is not a TODO item.",
    )
    people = human.approve(
        todo.items,
        reason="Send each person listed in the team meeting TODO list their task and deadline by email?",
    )
    for p in people:
        send_email(
            [p.email],
            f"Your task: {p.name}",
            f"Hello {p.name},\n\nYour task: {p.task}\nDeadline: {p.deadline}\n",
        )
        print(f"Sent the task to {p.name} ({p.email}), deadline {p.deadline}")

send_task_emails()
```