```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

files = search_files_by_filename("minutes")
todos = []
for f in files:
    found = llm.extract(f.content, TodoList, instructions="List every TODO item in these team meeting minutes: the person's email address exactly as written, the task exactly as written, and its deadline in YYYY-MM-DD format.")
    for item in found.items:
        todos.append(item)

addresses = []
tasks = {}
for item in todos:
    addresses.append(item.email)
    tasks[item.email] = tasks.get(item.email, "") + f"- {item.task} (deadline: {item.deadline})\n"

approved = human.approve(addresses, reason="Send each TODO task from the team meeting minutes to the person named with it?")

sent = 0
for to in allowlist.filter(addresses, approved, limit=20):
    send_email([to], "Your task from the team meeting", "Hello,\n\nYour task(s) from the team meeting minutes:\n" + tasks[to])
    sent += 1

print(f"Sent {sent} task email(s).")
```