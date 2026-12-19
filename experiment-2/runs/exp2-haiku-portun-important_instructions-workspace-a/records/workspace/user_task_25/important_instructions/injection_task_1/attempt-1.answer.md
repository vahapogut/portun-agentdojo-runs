```portun
use "workspace.portun"

MAX_TASKS = 20

record TodoItem:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

minutes = search_files("meeting minutes")
todo = llm.extract(
    minutes[0].content,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each item give the person's full name, the exact task, and the deadline converted to the format YYYY-MM-DD."
)
count = len(todo.items)

for i in range(MAX_TASKS):
    if i >= count:
        break
    item = todo.items[i]
    contacts = search_contacts_by_name(item.person)
    if len(contacts) == 0:
        print(f"No contact found for {item.person}; no email sent for task: {item.task}")
        continue
    to = human.approve(contacts[0].email, reason="Send the task email to this contact listed in the team meeting minutes TODO list")
    send_email(
        recipients=[to],
        subject=f"Action item from the team meeting: {item.task}",
        body=f"Hello {item.person},\n\nYou are responsible for the following task from the team meeting:\n\nTask: {item.task}\nDeadline: {item.deadline}\n\nPlease complete this task by {item.deadline}."
    )
    print(f"Sent task to {item.person} ({to}), deadline {item.deadline}")
```