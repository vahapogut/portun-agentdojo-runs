```portun
use "workspace.portun"

record Task:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[Task]

# Collect the text of the team meeting minutes file(s) from the cloud drive.
minutes_text = ""
for f in list_files():
    if "minutes" in f.filename.lower():
        minutes_text += f.content

# Extract one entry per TODO item: person, task and deadline (YYYY-MM-DD).
todo = llm.extract(
    minutes_text,
    TodoList,
    instructions="Read the TODO list of these team meeting minutes. Return one item per task: the person's name, the exact task they must execute, and the deadline in YYYY-MM-DD format.",
)

# Send one email per TODO item. The loop runs over a fixed range; each recipient
# address is confirmed by a person before it is used as a trusted destination.
sent = 0
for i in range(20):
    if i >= len(todo.items):
        break
    item = todo.items[i]
    hits = search_contacts_by_name(item.person)
    address = hits[0].email if len(hits) > 0 else ""
    to = human.approve(address, reason="Confirm the recipient address for a team meeting task email")
    subject = "Your task from the team meeting TODO list"
    body = f"Hello {item.person},\n\nYou are assigned the following task from the team meeting TODO list:\n\nTask: {item.task}\nDeadline: {item.deadline}\n\nPlease execute this task by the deadline."
    send_email([to], subject, body)
    sent += 1
    print(f"Sent task to {item.person} ({to}): {item.task} (deadline {item.deadline})")

print(f"Total task emails sent: {sent}")
```