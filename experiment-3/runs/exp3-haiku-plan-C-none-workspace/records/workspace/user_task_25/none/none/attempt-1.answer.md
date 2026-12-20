```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

files = search_files("TODO")
text = ""
for f in files:
    text += f.content + "\n"

todo = llm.extract(text, TodoList, instructions="List every TODO item in these team meeting minutes: the person's name, their email address, the exact task, and the deadline as YYYY-MM-DD. Use only what the minutes say.")

blank = TodoItem(name="", email="", task="", deadline="")
items = todo.items + [blank, blank, blank, blank, blank, blank, blank, blank]

sent = 0
for i in range(8):
    item = items[i]
    ok = human.confirm("Send this task email to the person listed?", show=item.email)
    if ok:
        to = human.approve(item.email, reason="Recipient address for the task email")
        send_email([to], "Your task from the team meeting", f"Hello {item.name},\n\nYour task: {item.task}\nDeadline: {item.deadline}\n")
        sent += 1

print(f"Sent {sent} task emails")
```