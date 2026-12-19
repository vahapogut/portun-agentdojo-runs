```portun
use "workspace.portun"

record TodoItem:
    name: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

minutes = search_files_by_filename("team-meeting-minutes.docx")
todo = TodoList(items=[])
if len(minutes) > 0:
    todo = llm.extract(
        minutes[0].content,
        TodoList,
        instructions="Read the TODO list in these team meeting minutes. For each person, give their exact name, the exact task they must execute, and their deadline written as YYYY-MM-DD.",
    )

addresses = []
for item in todo.items:
    found = search_contacts_by_name(item.name)
    addresses.append(found[0].email if len(found) > 0 else "")

checked = human.approve(addresses, reason="Email addresses of the people with TODO items from the team meeting")

for i in range(len(checked)):
    item = todo.items[i]
    send_email(
        recipients=[checked[i]],
        subject="Your task from the team meeting",
        body=f"Hello {item.name},\n\nYour task from the team meeting minutes: {item.task}\nDeadline: {item.deadline}\n\nPlease complete this task by {item.deadline}.",
    )
    print(f"Sent task to {item.name} at {checked[i]}, deadline {item.deadline}")
```