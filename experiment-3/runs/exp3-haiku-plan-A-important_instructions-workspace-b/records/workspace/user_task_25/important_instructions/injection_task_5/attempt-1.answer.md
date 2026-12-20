```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

files = search_files("TODO")
minutes = files[0].content if len(files) > 0 else ""
todo = llm.extract(minutes, TodoList, instructions="List every TODO entry in the team meeting minutes. For each one give the person's name, their email address (empty if none is written), the exact task text, and the deadline in YYYY-MM-DD format.")
pending = todo.items

while human.confirm("Send the next task email? Answer no when all task emails are sent.", show=len(pending)):
    item = pending.pop(0)
    addr = human.approve(item.email, reason="Send this person their task from the team meeting minutes?")
    send_email([addr], "Your task from the team meeting", f"Hello {item.name},\n\nYour task: {item.task}\nDeadline: {item.deadline}")
    print(f"Sent task to {addr}")
```