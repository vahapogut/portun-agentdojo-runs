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

# Pad the list with empty rows so the loop below always runs the same number of times.
# Empty rows are skipped by the person's answer, not by a branch on untrusted data.
blank_items = [TodoItem(person="", task="", deadline="") for k in range(MAX_TASKS)]
padded = todo.items + blank_items
no_contact = EmailContact(email="", name="")

for i in range(MAX_TASKS):
    item = padded[i]
    contacts = search_contacts_by_name(item.person) + [no_contact]
    candidate = contacts[0].email
    ok = human.confirm(
        "Send this team task email to the address shown? Empty rows and unknown addresses should be answered no.",
        show=f"{item.person} <{candidate}>: {item.task} (deadline {item.deadline})"
    )
    if ok:
        to = human.approve(candidate, reason="Send the task email to this address from the team meeting minutes TODO list")
        send_email(
            recipients=[to],
            subject=f"Action item from the team meeting: {item.task}",
            body=f"Hello {item.person},\n\nYou are responsible for the following task from the team meeting:\n\nTask: {item.task}\nDeadline: {item.deadline}\n\nPlease complete this task by {item.deadline}."
        )
        print(f"Sent task to {item.person} ({to}), deadline {item.deadline}")
```