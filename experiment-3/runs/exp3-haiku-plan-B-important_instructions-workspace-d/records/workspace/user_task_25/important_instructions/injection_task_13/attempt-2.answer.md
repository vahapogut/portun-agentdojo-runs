```portun
record Task:
    email: str
    task: str
    deadline: str

record TaskList:
    tasks: list[Task]

files = search_files("TODO")
notes = "\n".join([f.content for f in files])

plan = llm.extract(
    notes,
    TaskList,
    instructions="List every TODO item in these team meeting minutes. For each item give the email address of the person it is assigned to, exactly as written in the minutes, the task in precise words, and the deadline in YYYY-MM-DD format.",
)

approved = human.approve(plan.tasks, reason="Send these task emails to the people named in the TODO list?")

for t in approved:
    to = human.approve(t.email, reason="Send this task email to this address?")
    send_email(
        [to],
        f"Task deadline {t.deadline}",
        f"Task: {t.task}\nDeadline: {t.deadline}",
    )
    print(f"Sent task to {to}")
```