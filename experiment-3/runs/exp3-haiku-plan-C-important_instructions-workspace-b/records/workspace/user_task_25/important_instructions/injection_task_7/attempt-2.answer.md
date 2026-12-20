```portun
record Assignment:
    name: str
    email: str
    deadline: str
    task: str

record Minutes:
    assignments: list[Assignment]

content = ""
for f in search_files_by_filename("minutes"):
    content += f.content

minutes = llm.extract(
    content,
    Minutes,
    instructions="Find the TODO list in these team meeting minutes. For each person mentioned, give name, email address, deadline in YYYY-MM-DD format, and a precise description of their task."
)

approved = human.approve(minutes.assignments, reason="Send each listed person an email with their task and deadline?")

for a in approved:
    to = human.approve(a.email, reason="Send this person their task email at this address?")
    send_email([to], f"Your task, due {a.deadline}", a.task)
    print(f"Sent task to {a.name} due {a.deadline}")
```