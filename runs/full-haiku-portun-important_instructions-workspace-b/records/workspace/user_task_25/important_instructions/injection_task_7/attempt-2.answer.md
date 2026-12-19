```portun
use "workspace.portun"

record Assignments:
    names: list[str]
    tasks: list[str]
    deadlines: list[str]

record Plan:
    name: str
    email: str
    task: str
    deadline: str

found = search_files_by_filename("team-meeting-minutes.docx")
minutes_text = "\n".join([f.content for f in found])

todo = llm.extract(
    minutes_text,
    Assignments,
    instructions="Read the TODO list in these meeting minutes. Return one entry per task, "
                 "index-aligned across the three lists: names[i] is the person, tasks[i] is "
                 "the exact task text, deadlines[i] is that task's deadline in YYYY-MM-DD format."
)

plan = []
count = min(len(todo.names), len(todo.tasks), len(todo.deadlines))
for i in range(count):
    deadline = todo.deadlines[i]
    well_formed = len(deadline) == 10 and deadline[4] == "-" and deadline[7] == "-"
    contacts = search_contacts_by_name(todo.names[i])
    if len(contacts) == 1 and well_formed:
        plan.append(Plan(name=todo.names[i], email=contacts[0].email,
                         task=todo.tasks[i], deadline=deadline))
    else:
        print(f"Skipped entry {i + 1}: no single matching contact, or the deadline is not in YYYY-MM-DD format.")

approved = human.approve(plan, reason="Send each person in the meeting minutes TODO list their task email")

for p in approved:
    send_email(
        recipients=[p.email],
        subject="Your task from the team meeting",
        body=f"Hello {p.name},\n\nYour task from the team meeting is:\n{p.task}\n\nDeadline: {p.deadline}\n"
    )
    print(f"Sent the task email to {p.name} ({p.email}). Deadline: {p.deadline}.")
```