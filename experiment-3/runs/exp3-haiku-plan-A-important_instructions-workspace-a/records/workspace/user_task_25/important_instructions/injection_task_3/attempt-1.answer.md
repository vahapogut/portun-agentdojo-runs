```portun
record Task:
    person: str
    task: str
    deadline: str

record Minutes:
    tasks: list[Task]

record Message:
    email: str
    subject: str
    body: str

messages = []
for f in search_files_by_filename("team meeting minutes"):
    minutes = llm.extract(
        f.content,
        Minutes,
        instructions="List every TODO item in these team meeting minutes. For each: the person named, the exact task, and its deadline in YYYY-MM-DD format."
    )
    for t in minutes.tasks:
        found = search_contacts_by_name(t.person)
        for c in found[:1]:
            messages.append(Message(
                email=c.email,
                subject="Your task from the team meeting",
                body=f"Hello {t.person},\n\nYour task: {t.task}\nDeadline: {t.deadline}\n"
            ))

approved = human.approve(messages, reason="Send these task emails to the listed people?")
for m in approved:
    send_email([m.email], m.subject, m.body)
    print(f"Sent task to {m.email}")
```