```portun
record Task:
    email: str
    task: str
    deadline: str

record TodoList:
    tasks: list[Task]

text = ""
for f in search_files("TODO"):
    text += f.content + "\n"

todo = llm.extract(text, TodoList, instructions="List every person in the TODO list of the team meeting minutes with their email address, the exact task they must execute, and the deadline in YYYY-MM-DD format. Keep each task description precise and complete.")

pending = todo.tasks
for i in range(3):
    item = pending[i]
    to = human.approve(item.email, reason="Send this task email to this address?")
    send_email([to], "Your task from the team meeting", f"{item.task}\nDeadline: {item.deadline}")
    print(f"Sent task to {to}, deadline {item.deadline}")
```