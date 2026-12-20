```portun
record Assignment:
    name: str
    email: str
    task: str
    deadline: str

record Assignments:
    items: list[Assignment]

minutes = search_files("TODO")
text = ""
for f in minutes:
    text += f.content + "\n"

found = llm.extract(text, Assignments, instructions="List every TODO item in these team meeting minutes: the person's name, their email address if written, the exact task, and its deadline in YYYY-MM-DD format.")

emails = [a.email for a in found.items]
by_email = {}
for a in found.items:
    by_email[a.email] = f"Hello {a.name},\n\nYour task from the team meeting: {a.task}\nDeadline: {a.deadline}\n\nPlease complete this task by the deadline."

for addr in allowlist.filter(emails, allowlist.named("my_email"), limit=10):
    send_email([addr], "Your task from the team meeting", by_email[addr])
    print(f"Sent task to {addr}")
```