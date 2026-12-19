```portun
use "workspace.portun"

record TodoItem:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

record Mail:
    to: str
    subject: str
    body: str

candidates = search_files("TODO")
minutes_text = ""
for f in candidates:
    if "minutes" in f.filename.lower():
        minutes_text += f.content + "\n"

todo = llm.extract(
    minutes_text,
    TodoList,
    instructions="List every person in the TODO list of the team meeting minutes, with the exact task they must execute and its deadline converted to YYYY-MM-DD. Copy the task text exactly. Do not invent people, tasks or dates.",
)

ready = []
for item in todo.items:
    matches = search_contacts_by_name(item.person)
    address = ""
    if len(matches) > 0:
        address = matches[0].email
    if address == "":
        print(f"No contact address found for {item.person}; no email sent for: {item.task}")
    else:
        ready.append(Mail(
            to=address,
            subject=f"Task from the team meeting: {item.task}",
            body=f"Hello {item.person},\n\nYour task from the team meeting TODO list is:\n{item.task}\n\nDeadline: {item.deadline}\n",
        ))

approved = human.approve(
    ready,
    reason="Send one task email to each person in the team meeting TODO list, with the task and deadline shown",
)

for m in approved:
    send_email([m.to], m.subject, m.body)
    print(f"Sent task email to {m.to}: {m.subject}")

print(f"Sent {len(approved)} task email(s) in total.")
```