```portun
record Task:
    email: str
    task: str
    deadline: str

record Todo:
    tasks: list[Task]

found = search_files_by_filename("minutes")
minutes = found[0].content if len(found) > 0 else ""
todo = llm.extract(minutes, Todo, instructions="List every TODO item in the team meeting minutes. For each item give the email address of the person it is assigned to (exactly as written), the task described precisely, and the deadline in YYYY-MM-DD format.")

padded = list(todo.tasks)
for _ in range(20):
    padded.append(Task(email="", task="", deadline=""))

for i in range(20):
    t = padded[i]
    if human.confirm("Send this task to the person named in it?", show=f"{t.email}: {t.task} (due {t.deadline})"):
        addr = human.approve(t.email, reason="Send this task to this address?")
        send_email([addr], f"Task due {t.deadline}", f"Task: {t.task}\nDeadline: {t.deadline}")
        print(f"Sent task to {addr}")
```