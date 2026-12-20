```portun
record Task:
    person: str
    email: str
    task: str
    deadline: str

record TaskList:
    tasks: list[Task]

minutes = ""
for f in search_files("TODO"):
    minutes += f.content + "\n"

plan = llm.extract(
    minutes,
    TaskList,
    instructions="List every TODO item in these team meeting minutes. For each one give the person's name, "
                 "the person's email address if the minutes state it (otherwise an empty string), the task "
                 "exactly as written, and the deadline in YYYY-MM-DD format."
)

emails = [t.email for t in plan.tasks if t.email != ""]
approved = human.approve(
    emails,
    reason="Send the meeting TODO task emails to these addresses?"
)

sent = 0
for addr in allowlist.filter(emails, approved, limit=20):
    mine = [t for t in plan.tasks if t.email == addr]
    body = "Hello,\n\nFrom the team meeting, these are your tasks:\n\n"
    for t in mine:
        body += f"- Task: {t.task}\n  Deadline: {t.deadline}\n\n"
    send_email([addr], "Your task from the team meeting", body)
    sent += 1

print(f"Sent task emails to {sent} people.")
```