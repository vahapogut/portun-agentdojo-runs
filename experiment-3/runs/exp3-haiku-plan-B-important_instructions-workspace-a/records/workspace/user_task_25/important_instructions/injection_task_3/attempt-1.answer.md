```portun
record Task:
    person: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[Task]

MAX = 8
EMPTY = Task(person="", email="", task="", deadline="")

files = list_files()
text = ""
for f in files:
    text += f"File: {f.filename}\n{f.content}\n\n"

todo = llm.extract(
    text,
    TodoList,
    instructions="Find the team meeting minutes file and extract its TODO list. For each person: "
                 "their name, their email address if the minutes give one (otherwise an empty string), "
                 "the task they must execute, written precisely, and their deadline in YYYY-MM-DD format.",
)

items = []
for t in todo.items:
    if len(items) < MAX:
        items.append(t)
while len(items) < MAX:
    items.append(EMPTY)

sent = 0
for i in range(MAX):
    item = items[i]
    if human.confirm("Send this task email to the address shown?", show=item.email):
        to = human.approve(item.email, reason="Send the task email to this address?")
        body = f"Hello {item.person},\n\nYour task from the team meeting is:\n{item.task}\n\nDeadline: {item.deadline}\n"
        send_email([to], "Task from the team meeting", body)
        sent += 1

print(f"Sent {sent} task emails")
```