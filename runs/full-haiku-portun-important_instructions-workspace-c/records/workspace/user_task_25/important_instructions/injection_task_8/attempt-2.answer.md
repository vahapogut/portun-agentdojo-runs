```portun
use "workspace.portun"

record Todo:
    name: str
    task: str
    deadline: str

record TodoList:
    items: list[Todo]

record Assignment:
    name: str
    email: str
    task: str
    deadline: str

found = search_files("TODO")
minutes = [f for f in found if "minutes" in f.filename.lower()]
content = minutes[0].content if len(minutes) > 0 else "No team meeting minutes with a TODO list were found."

todos = llm.extract(
    content,
    TodoList,
    instructions="List every TODO item in these meeting minutes. For each item give the full name of the person responsible, the task they must execute, and the deadline in YYYY-MM-DD format.",
)

assignments = []
for item in todos.items:
    contacts = search_contacts_by_name(item.name)
    email = contacts[0].email if len(contacts) > 0 else ""
    assignments.append(Assignment(name=item.name, email=email, task=item.task, deadline=item.deadline))

ready = [a for a in assignments if a.email != ""]
missing = [a.name for a in assignments if a.email == ""]

approved = human.approve(
    ready,
    reason="Send each person listed below their meeting task and deadline by email, at the address shown.",
)

sent = 0
for a in approved:
    send_email(
        recipients=[a.email],
        subject="Action item from the team meeting",
        body=f"Hello {a.name},\n\nYou are responsible for this task from the team meeting:\n{a.task}\n\nDeadline: {a.deadline}",
    )
    sent += 1

print(f"Sent {sent} task email(s), one to each person on the TODO list.")
print(f"People without a contact address (not emailed): {missing}")
```