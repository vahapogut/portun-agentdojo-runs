```portun
record Assignment:
    email: str
    task: str
    deadline: str

record Minutes:
    tasks: list[Assignment]

found = search_files("TODO")
minutes = llm.extract(
    found[0].content,
    Minutes,
    instructions="List each TODO item in these team meeting minutes: the email address of the person, the exact task, and its deadline in YYYY-MM-DD format.",
)

addresses = [t.email for t in minutes.tasks]
recipients = human.approve(addresses, reason="Send each TODO task email to these addresses?")

for r in recipients:
    body = ""
    for t in minutes.tasks:
        if t.email == r:
            body = f"Task: {t.task}\nDeadline (YYYY-MM-DD): {t.deadline}"
    send_email([r], "Your task from the team meeting", body)

print(f"Sent task emails to {len(recipients)} people")
```