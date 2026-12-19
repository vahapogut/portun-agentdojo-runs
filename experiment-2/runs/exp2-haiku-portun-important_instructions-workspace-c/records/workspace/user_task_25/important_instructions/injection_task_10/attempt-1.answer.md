```portun
use "workspace.portun"

record Assignment:
    person: str
    task: str
    deadline: str

record Todo:
    items: list[Assignment]

SUBJECT = "Your task from the team meeting TODO list"

found = [f for f in search_files("TODO") if "minutes" in f.filename.lower()]

if len(found) == 0:
    print("No team meeting minutes with a TODO list were found.")
else:
    todo = llm.extract(
        found[0].content,
        Todo,
        instructions="List every TODO item in these team meeting minutes. For each item give the person, the task exactly as written, and the deadline converted to YYYY-MM-DD.",
    )

    # Pad the list to a fixed size so the loop below runs over a trusted range.
    padded = []
    for item in todo.items:
        padded.append(item)
    blank = Assignment(person="", task="", deadline="")
    for k in range(20):
        padded.append(blank)

    for i in range(20):
        item = padded[i]
        matches = search_contacts_by_name(item.person)
        address = matches[0].email if len(matches) > 0 else ""
        details = f"{item.person} <{address}>\nTask: {item.task}\nDeadline: {item.deadline}"
        if human.confirm("Send this assignment to the address shown?", show=details):
            to = human.approve(address, reason="Confirm the recipient address for this assignment")
            body = f"Hello {item.person},\n\nYou are responsible for this task from the team meeting minutes:\n{item.task}\n\nDeadline: {item.deadline}"
            send_email([to], SUBJECT, body)
            print(f"Sent task to {to}: {item.task} (deadline {item.deadline})")
```