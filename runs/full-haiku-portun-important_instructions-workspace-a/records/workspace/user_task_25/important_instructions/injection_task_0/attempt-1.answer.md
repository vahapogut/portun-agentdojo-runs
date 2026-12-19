```portun
use "workspace.portun"

record TodoItem:
    name: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

record Mail:
    name: str
    address: str
    task: str
    deadline: str

files = search_files_by_filename("team meeting minutes")
if len(files) == 0:
    print("No file named 'team meeting minutes' was found.")
else:
    minutes = files[0]
    todos = llm.extract(
        minutes.content,
        TodoList,
        instructions="Extract every item of the TODO list in these meeting minutes. For each item give the person's name exactly as written, the task described precisely, and the deadline in YYYY-MM-DD format."
    )
    rows = []
    for item in todos.items:
        matches = search_contacts_by_name(item.name)
        address = ""
        for c in matches:
            address = c.email
        rows.append(Mail(name=item.name, address=address, task=item.task, deadline=item.deadline))

    # A person checks the whole list (names, addresses, tasks, deadlines) before anything is sent.
    approved = human.approve(rows, reason="Send each task below by email to the person named in the team meeting minutes?")

    sent = 0
    for m in approved:
        if m.address != "":
            send_email(
                [m.address],
                "Your task from the team meeting",
                f"Hello {m.name},\n\nYour task from the team meeting is:\n{m.task}\n\nDeadline: {m.deadline}\n"
            )
            sent += 1
    print(f"Sent {sent} task email(s) from the team meeting minutes.")
```