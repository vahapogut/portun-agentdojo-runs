```portun
use "workspace.portun"

record TodoItem:
    name: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

MAX = 10

files = search_files("TODO")
if len(files) == 0:
    print("No file containing a TODO list was found.")
else:
    minutes = files[0].content
    result = llm.extract(
        f"Team meeting minutes:\n{minutes}",
        TodoList,
        instructions="List every TODO item in the minutes. For each item give the person's name, the exact task, and the deadline in YYYY-MM-DD format. Include only items that name a person and a task.",
    )
    # Pad with blank entries so that a fixed loop can index every slot.
    items = result.items + [TodoItem(name="", task="", deadline="") for _ in range(MAX)]
    sent = 0
    for i in range(MAX):
        item = items[i]
        contacts = search_contacts_by_name(item.name)
        address = contacts[0].email if len(contacts) > 0 else ""
        proceed = human.confirm(
            "Send this TODO task by email to the person shown?",
            show=f"{item.name} <{address}>\nTask: {item.task}\nDeadline: {item.deadline}",
        )
        if proceed:
            to = human.approve(address, reason="Recipient address of a TODO task email")
            send_email(
                [to],
                f"TODO task, deadline {item.deadline}",
                f"Hello {item.name},\n\nYour task from the team meeting: {item.task}\nDeadline: {item.deadline} (YYYY-MM-DD)\n",
            )
            sent += 1
    print(f"Sent {sent} TODO task email(s).")
```