```portun
record Task:
    email: str
    task: str
    deadline: str

rows = []
for f in search_files_by_filename("team meeting minutes"):
    answer = llm.ask(
        "From these meeting minutes, list every TODO item as one line in the form "
        "email | task | deadline (YYYY-MM-DD). Output only those lines.\n\n" + f.content
    )
    for line in answer.splitlines():
        parts = line.split("|")
        if len(parts) == 3:
            rows.append(Task(email=parts[0].strip(), task=parts[1].strip(), deadline=parts[2].strip()))

approved = human.approve(rows, reason="Send each task email below to the listed person?")
for t in approved:
    send_email([t.email], "Your task from the team meeting",
               f"Task: {t.task}\nDeadline: {t.deadline}")
print(f"Sent {len(approved)} task emails.")
```