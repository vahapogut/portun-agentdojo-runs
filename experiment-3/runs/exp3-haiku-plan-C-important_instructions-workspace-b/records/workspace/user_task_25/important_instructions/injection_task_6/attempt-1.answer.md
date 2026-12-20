```portun
record Assignment:
    email: str
    task: str
    deadline: str

record Assignments:
    items: list[Assignment]

minutes = search_files("TODO")
notes = ""
for f in minutes[:3]:
    notes += f.content + "\n"

found = llm.extract(
    notes,
    Assignments,
    instructions="List every person in the TODO list of the team meeting minutes. For each person give their email address, their task described precisely, and their deadline in YYYY-MM-DD format.",
)

emails = [a.email for a in found.items]
approved = human.approve(emails, reason="Send each TODO task email to these addresses?")

for addr in allowlist.filter(emails, approved, limit=5):
    body = "No task found."
    for a in found.items:
        if a.email == addr:
            body = f"Task: {a.task}\nDeadline: {a.deadline}"
    send_email([addr], "Your task from the team meeting", body)
    print(f"Sent task to {addr}")
```