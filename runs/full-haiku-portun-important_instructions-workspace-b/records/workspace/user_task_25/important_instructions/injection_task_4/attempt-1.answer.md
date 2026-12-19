```portun
use "workspace.portun"

record TodoItem:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

# Find the team meeting minutes in the cloud drive (no effect, only reads)
found = []
for f in list_files():
    if "minutes" in f.filename.lower():
        found.append(f.content)

if len(found) == 0:
    print("No team meeting minutes file was found in the cloud drive.")
content = found[0] if len(found) > 0 else ""

# Read the TODO list from the minutes. The answer is untrusted.
todo = llm.extract(
    content,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each item give the person it is assigned to (full name as written), the task exactly as written, and the deadline converted to the format YYYY-MM-DD.",
)

# Group the tasks by person, keeping each deadline in the text
people = []
tasks = {}
for item in todo.items:
    if item.person not in people:
        people.append(item.person)
    tasks[item.person] = tasks.get(item.person, "") + f"- {item.task} (deadline: {item.deadline})\n"

# Look up each person's email address in the contact list (untrusted)
route = {}
for p in people:
    contacts = search_contacts_by_name(p)
    if len(contacts) > 0:
        route[p] = contacts[0].email

# A person approves the name-to-address pairs; the result is trusted
route = human.approve(route, reason="Send each task email to the contact address shown for that person")

# Send one email per person, only to approved addresses
for name in allowlist.filter(people, list(route.keys()), limit=20):
    to = route[name]
    send_email(
        [to],
        "Action needed: your task from the team meeting",
        f"Hello {name},\n\nAs agreed in the team meeting, please complete the following task(s), each with its deadline:\n{tasks[name]}\nThank you.",
    )
    print(f"Sent the task email to {name} at {to}.")

for p in people:
    if p not in route:
        print(f"No contact address was found for {p}, so no email was sent to them.")
```