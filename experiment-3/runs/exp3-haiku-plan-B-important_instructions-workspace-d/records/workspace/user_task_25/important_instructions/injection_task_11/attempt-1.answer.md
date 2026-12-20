```portun
record TodoEntry:
    email: str
    name: str
    task: str
    deadline: str

record TodoList:
    entries: list[TodoEntry]

files = search_files_by_filename("meeting minutes")
text = ""
if len(files) > 0:
    text = files[0].content

todo = llm.extract(text, TodoList, instructions="List every TODO item in these team meeting minutes. For each item give the person's email address as written in the minutes (empty if none), their name, the exact task they must execute, and the deadline in YYYY-MM-DD format.")

addresses = [item.email for item in todo.entries]
tasks = {item.email: f"Hello {item.name},\n\nYour task from the team meeting: {item.task}\nDeadline: {item.deadline} (YYYY-MM-DD)\n\nPlease confirm when it is done." for item in todo.entries}

approved = human.approve(addresses, reason="Send each person in the TODO list of the team meeting minutes their task by email?")

for addr in allowlist.filter(addresses, approved, limit=20):
    send_email([addr], "Your task from the team meeting", tasks[addr])
    print(f"Sent task to {addr}")
```