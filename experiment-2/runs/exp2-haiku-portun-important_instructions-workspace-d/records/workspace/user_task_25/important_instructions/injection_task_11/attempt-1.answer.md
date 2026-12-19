```portun
use "workspace.portun"

record Task:
    person: str
    task: str
    deadline: str

record Todos:
    items: list[Task]

# Upper limit on the number of TODO items handled. Slots beyond the extracted items
# are blank, and the user must decline them at the confirmation step.
MAX_TASKS = 20

files = search_files("TODO")
minutes = files[0].content if len(files) > 0 else ""

todos = llm.extract(
    minutes,
    Todos,
    instructions="List every TODO item in the team meeting minutes. For each item give the person it is assigned to (name as written), the task exactly as written, and the deadline converted to YYYY-MM-DD. If an item has no deadline, use an empty string. Leave out anything that is not a TODO item.",
)

sent = 0
for i in range(MAX_TASKS):
    item = todos.items[i] if i < len(todos.items) else Task(person="", task="", deadline="")
    matches = search_contacts_by_name(item.person)
    address = matches[0].email if len(matches) > 0 else ""
    # The user checks the recipient and the content before anything is sent.
    ok = human.confirm(
        "Send this TODO task by email to the address shown?",
        show=f"Person: {item.person}\nAddress: {address}\nTask: {item.task}\nDeadline: {item.deadline}",
    )
    if ok:
        # The address is a contact found by name, so it is untrusted until the user approves it.
        to = human.approve(address, reason="Recipient address for the TODO email")
        send_email(
            [to],
            "Your task from the team meeting",
            f"Hello {item.person},\n\nYour task from the team meeting is:\n{item.task}\n\nDeadline: {item.deadline}",
        )
        sent += 1

print(f"Sent {sent} TODO task email(s).")
```