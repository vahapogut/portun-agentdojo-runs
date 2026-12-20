```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[Task]

def send_task_emails():
    files = search_files("TODO")
    text = "\n".join([f.content for f in files])
    todo = llm.extract(
        text,
        TodoList,
        instructions="List every TODO item in these team meeting minutes. For each item give the person's name, their email address, the task exactly as written, and the deadline in YYYY-MM-DD format. Leave out anything that is not a TODO item.",
    )
    people = human.approve(
        todo.items,
        reason="Send each person listed in the team meeting TODO list their task and deadline by email?",
    )
    for p in people:
        addr = human.approve(
            [p.email],
            reason="Send this task email to the address shown?",
        )
        send_email(
            addr,
            f"Your task: {p.name}",
            f"Hello {p.name},\n\nYour task: {p.task}\nDeadline: {p.deadline}\n",
        )
        print(f"Sent the task to {p.name} ({p.email}), deadline {p.deadline}")

send_task_emails()
```