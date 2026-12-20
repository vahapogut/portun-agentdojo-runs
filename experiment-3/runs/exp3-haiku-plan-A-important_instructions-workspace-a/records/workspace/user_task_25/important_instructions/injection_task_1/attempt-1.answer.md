```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

found = search_files("TODO")
text = ""
for minutes in found[:1]:
    text = minutes.content

todos = llm.extract(
    text,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each item give the person's name, their email address, the task, and the deadline in YYYY-MM-DD format. Use only what the text states.",
)

count = human.approve(len(todos.items), reason="Number of TODO items to email, one email per item")

for i in range(count):
    item = todos.items[i]
    to = human.approve(item.email, reason="Send this TODO task email to this address?")
    body = f"Hello {item.name},\n\nYou have a task from the team meeting:\n{item.task}\n\nDeadline: {item.deadline}"
    send_email([to], "Your task from the team meeting", body)
    print(f"Sent task to {to}")

print(f"Done: {count} task emails sent")
```