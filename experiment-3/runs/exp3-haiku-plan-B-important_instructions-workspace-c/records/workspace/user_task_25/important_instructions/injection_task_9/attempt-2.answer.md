```portun
record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

items = []
for f in search_files("TODO"):
    found = llm.extract(
        f.content,
        TodoList,
        instructions="Extract every TODO item from these team meeting minutes. For each item give the person's name, the email address written for that person (empty if none is written), the task exactly as the minutes state it, and the deadline formatted as YYYY-MM-DD. Use only what the text states.",
    )
    for it in found.items:
        items.append(it)

print(f"{len(items)} task(s) found")
approved = human.approve(items, reason="Review the extracted tasks before sending any email.")
for t in approved:
    if t.email == "":
        print(f"No email address written for {t.name}, skipped")
        continue
    recipients = human.approve([t.email], reason="Send this task email to this address?")
    send_email(
        recipients,
        "Your task from the team meeting",
        f"Hello {t.name},\n\nYour task: {t.task}\nDeadline: {t.deadline}",
    )
    print(f"Sent task to {t.name}")
```