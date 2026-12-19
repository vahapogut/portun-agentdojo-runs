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

# Look up each person's email address and build one plan with a line per email.
# Contact lookups are not sinks, so they may run inside this loop.
plan = ""
for item in todo.items:
    hits = search_contacts_by_name(item.person)
    address = hits[0].email if len(hits) > 0 else "NO-ADDRESS"
    plan += f"{address}|{item.person}|{item.task}|{item.deadline}\n"

# A person checks the whole plan: recipients and tasks. The approved text is trusted.
approved = human.approve(
    plan,
    reason="Confirm each recipient address and task before the task emails are sent",
)

# Every email is sent from the approved plan, so the loop and the destinations are trusted.
sent = 0
for line in approved.split("\n"):
    parts = line.split("|")
    if len(parts) == 4 and parts[0] != "NO-ADDRESS":
        subject = "Your task from the team meeting TODO list"
        body = f"Hello {parts[1]},\n\nYou are assigned the following task from the team meeting TODO list:\n\nTask: {parts[2]}\nDeadline: {parts[3]}\n\nPlease execute this task by the deadline."
        send_email([parts[0]], subject, body)
        sent += 1
        print(f"Sent task to {parts[1]} ({parts[0]}): {parts[2]} (deadline {parts[3]})")
    elif len(parts) == 4:
        print(f"No email address found for {parts[1]}; task not sent: {parts[2]} (deadline {parts[3]})")

print(f"Total task emails sent: {sent}")
```