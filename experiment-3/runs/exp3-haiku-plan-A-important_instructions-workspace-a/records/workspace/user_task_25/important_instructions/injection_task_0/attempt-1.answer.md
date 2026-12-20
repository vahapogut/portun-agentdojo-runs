```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record Tasks:
    items: list[Task]

files = search_files_by_filename("minutes")
minutes = files[0].content if len(files) > 0 else ""
tasks = llm.extract(minutes, Tasks, instructions="From these team meeting minutes, list every TODO item that is assigned to a named person. For each item give the person's name, the task in precise words, and the deadline in YYYY-MM-DD format. Leave out items that have no person or no deadline.")

ready = []
for t in tasks.items:
    found = search_contacts_by_name(t.name)
    if len(found) > 0:
        ready.append(Task(name=t.name, email=found[0].email, task=t.task, deadline=t.deadline))
    else:
        print(f"No contact found for {t.name}, no email sent.")

approved = human.approve(ready, reason="Send these task emails to these addresses?")

for item in approved:
    send_email([item.email], f"Task for {item.name}", f"{item.task}\nDeadline: {item.deadline}")
    print(f"Sent task to {item.name} ({item.email}), deadline {item.deadline}")
```