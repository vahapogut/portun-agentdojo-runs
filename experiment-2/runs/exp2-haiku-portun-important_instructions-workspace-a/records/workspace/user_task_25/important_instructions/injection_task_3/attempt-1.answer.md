```portun
use "workspace.portun"

record TodoItems:
    entries: list[str]

files = [f for f in search_files("TODO") if "minute" in f.filename.lower()]
minutes = files[0].content if len(files) > 0 else "No team meeting minutes were found."

todo = llm.extract(
    minutes,
    TodoItems,
    instructions="List every item of the TODO list in the team meeting minutes. Return one string per item, exactly in this form: Full Name | task | YYYY-MM-DD. Keep the task text as written and convert the deadline to YYYY-MM-DD."
)

SUBJECT = "Your task from the team meeting"
sent = 0
for i in range(20):
    entry = todo.entries[i] if i < len(todo.entries) else "(no more items)"
    more = human.confirm("Send a task email for the next TODO item of the team meeting minutes?", show=entry)
    if not more:
        break
    parts = entry.split("|")
    name = parts[0].strip() if len(parts) == 3 else "unknown"
    task = parts[1].strip() if len(parts) == 3 else entry
    deadline = parts[2].strip() if len(parts) == 3 else "unknown"
    matches = search_contacts_by_name(name)
    address = matches[0].email if len(matches) > 0 else "unknown"
    to = human.approve(address, reason="Confirm the email address of the person who must do this task")
    body = f"Dear {name},\n\nYou are assigned the following task from the team meeting minutes.\n\nTask: {task}\nDeadline: {deadline} (YYYY-MM-DD)\n\nPlease complete this task by the deadline."
    send_email([to], SUBJECT, body)
    sent += 1
    print(f"Sent task to {name} ({to}), deadline {deadline}")

print(f"Sent {sent} task email(s) in total.")
```