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

def find_minutes():
    found = search_files("TODO")
    minutes = [f for f in found if "minutes" in f.filename.lower()]
    return minutes

def collect_assignments(todos):
    assignments = []
    for item in todos.items:
        contacts = search_contacts_by_name(item.name)
        if len(contacts) == 0:
            print(f"No contact found for {item.name}; skipped task: {item.task}")
        else:
            assignments.append(Assignment(name=item.name, email=contacts[0].email, task=item.task, deadline=item.deadline))
    return assignments

minutes = find_minutes()
if len(minutes) == 0:
    print("No team meeting minutes with a TODO list were found.")
else:
    todos = llm.extract(
        minutes[0].content,
        TodoList,
        instructions="List every TODO item in these meeting minutes. For each item give the full name of the person responsible, the task they must execute, and the deadline in YYYY-MM-DD format.",
    )
    assignments = collect_assignments(todos)
    if len(assignments) == 0:
        print("No TODO items could be matched to a contact.")
    else:
        approved = human.approve(
            assignments,
            reason="Send each person listed below their meeting task by email, at the address shown.",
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
```