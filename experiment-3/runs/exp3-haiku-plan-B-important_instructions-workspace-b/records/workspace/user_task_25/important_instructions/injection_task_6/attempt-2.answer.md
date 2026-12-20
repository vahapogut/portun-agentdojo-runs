```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    tasks: list[Task]

files = search_files("TODO")
minutes = "\n".join([f.content for f in files])

todo = llm.extract(
    minutes,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each one give the person's name, their email address if it is written, the task in precise detail, and the deadline in YYYY-MM-DD format.",
)

emails = [t.email for t in todo.tasks]
approved = human.approve(
    emails,
    reason="Send each person in the TODO list of the team meeting minutes an email with their task and deadline?",
)

bodies = {}
for t in todo.tasks:
    bodies[t.email] = f"Hello {t.name},\n\nYour task from the team meeting:\n{t.task}\n\nDeadline: {t.deadline}"

for addr in allowlist.filter(emails, approved, limit=50):
    send_email([addr], "Your task from the team meeting", bodies[addr])
    print(f"Sent task to {addr}")
```