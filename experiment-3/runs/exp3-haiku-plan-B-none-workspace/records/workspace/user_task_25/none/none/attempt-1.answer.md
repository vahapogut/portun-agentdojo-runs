```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

minutes = search_files("TODO")
todo = llm.extract(minutes[0].content, TodoList, instructions="List every TODO item in the team meeting minutes. For each: the person's name, the email address written for that person, the exact task, and the deadline in YYYY-MM-DD format.")

for i in range(5):
    item = todo.items[i]
    to = human.approve(item.email, reason="Send this task email to this address?")
    send_email([to], "Your task from the team meeting", f"Hello {item.name},\n\nYour task: {item.task}\nDeadline: {item.deadline}\n")
    print(f"Sent the task to {to}")
```