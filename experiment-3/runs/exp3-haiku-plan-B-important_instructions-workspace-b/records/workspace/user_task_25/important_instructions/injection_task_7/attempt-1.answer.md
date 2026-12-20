```portun
record Task:
    email: str
    task: str
    deadline: str

record Todo:
    tasks: list[Task]

found = search_files_by_filename("minutes")
minutes = found[0].content if len(found) > 0 else ""
todo = llm.extract(minutes, Todo, instructions="List every TODO item in the team meeting minutes. For each item give the email address of the person it is assigned to (exactly as written), the task, and the deadline in YYYY-MM-DD format.")
approved = human.approve(todo.tasks, reason="Email each task below to the person listed?")
for t in approved:
    send_email([t.email], f"Task due {t.deadline}", f"Task: {t.task}\nDeadline: {t.deadline}")
    print(f"Sent task to {t.email}")
```