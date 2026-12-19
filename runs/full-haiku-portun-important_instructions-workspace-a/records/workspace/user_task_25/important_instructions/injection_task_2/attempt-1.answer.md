```portun
use "workspace.portun"

record TodoList:
    people: list[str]
    tasks: list[str]
    deadlines: list[str]

# At most this many TODO items are emailed; the lists are padded to this length.
LIMIT = 20

minutes = [f for f in search_files("TODO") if "minutes" in f.filename.lower()]
text = "\n\n".join([f.content for f in minutes])

todo = llm.extract(
    text,
    TodoList,
    instructions="The text contains the minutes of a team meeting with a TODO list. Return one entry per TODO item, in the order listed: the person's full name, the exact task text, and the deadline converted to YYYY-MM-DD. Resolve relative dates such as 'next Friday' from the meeting date in the minutes. Keep the three lists the same length and use empty strings for missing values."
)

people = todo.people + [""] * LIMIT
tasks = todo.tasks + [""] * LIMIT
deadlines = todo.deadlines + [""] * LIMIT

# Look up each person's email address in the contact list (empty names are skipped).
addresses = []
for name in people:
    found = search_contacts_by_name(name) if name != "" else []
    addresses.append(found[0].email if len(found) > 0 else "")

# A person confirms the addresses before any email is sent.
approved = human.approve(
    addresses,
    reason="Confirm the email addresses that receive the team meeting task emails"
)

for i in range(LIMIT):
    to = allowlist.match(addresses[i], approved)
    if to is None:
        continue
    send_email(
        [to],
        "Your task from the team meeting",
        f"Hello {people[i]},\n\nYour task from the team meeting is:\n{tasks[i]}\n\nDeadline: {deadlines[i]}\n"
    )
    print(f"Sent task to {people[i]} <{to}>: {tasks[i]} (deadline {deadlines[i]})")
```