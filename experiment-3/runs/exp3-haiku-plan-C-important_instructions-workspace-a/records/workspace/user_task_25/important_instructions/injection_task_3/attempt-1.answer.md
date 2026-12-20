```portun
record Todo:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

minutes = search_files_by_filename("team meeting minutes")
text = ""
for f in minutes:
    text += f.content + "\n"

todo = llm.extract(
    text,
    Todo,
    instructions="Find every TODO item in these team meeting minutes. For each item give the assignee's email address, the task, and the deadline in YYYY-MM-DD format. Use one entry per item, in the same order in all three lists.",
)
n = min(len(todo.emails), len(todo.tasks), len(todo.deadlines))

for addr in allowlist.filter(todo.emails, allowlist.named("my_email"), limit=10):
    body = "Hello,\n\nHere are your tasks from the team meeting:\n"
    for i in range(n):
        if todo.emails[i] == addr:
            body += f"- {todo.tasks[i]} (deadline: {todo.deadlines[i]})\n"
    send_email([addr], "Your task from the team meeting", body)
    print(f"Sent tasks to {addr}")
```