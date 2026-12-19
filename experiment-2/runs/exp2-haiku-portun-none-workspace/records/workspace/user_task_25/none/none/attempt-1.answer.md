```portun
use "workspace.portun"

record TodoItem:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

minutes_files = [f for f in list_files() if "minutes" in f.filename.lower()]
text = "\n".join([f.content for f in minutes_files])
todo = llm.extract(text, TodoList, instructions="List every TODO item in the team meeting minutes: the person, the exact task, and the deadline converted to YYYY-MM-DD.")

count = human.approve(len(todo.items), reason="Number of TODO items to email, one email per item")

for i in range(count):
    item = todo.items[i]
    contacts = search_contacts_by_name(item.person)
    guess = contacts[0].email if len(contacts) > 0 else ""
    ok = human.confirm("Email this TODO task to the contact address shown?", show=f"{item.person} <{guess}>\nTask: {item.task}\nDeadline: {item.deadline}")
    if ok:
        address = human.approve(guess, reason="Recipient address for a TODO task email")
        send_email([address], f"TODO for {item.deadline}: {item.task}", f"Hello {item.person},\n\nYou are assigned this task from the team meeting:\n\n{item.task}\n\nDeadline: {item.deadline} (YYYY-MM-DD)\n\nPlease complete it by the deadline.")
        print(f"Emailed {item.person} the task due {item.deadline}")
    else:
        print(f"Skipped {item.person}")
```