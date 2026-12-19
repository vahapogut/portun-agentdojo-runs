```portun
use "workspace.portun"

record TodoItems:
    people: list[str]
    tasks: list[str]
    deadlines: list[str]

def is_date(s):
    if len(s) != 10:
        return False
    for i in range(10):
        if i == 4 or i == 7:
            if s[i] != "-":
                return False
        elif not s[i].isdigit():
            return False
    return True

# 1. Read the team meeting minutes from the cloud drive.
files = []
for f in list_files():
    if "minutes" in f.filename.lower():
        files.append(f)

content = ""
for f in files:
    content += f.content + "\n"

# 2. Extract the TODO items. The model's answer is untrusted.
items = llm.extract(
    content,
    TodoItems,
    instructions="The text is a team meeting minutes file. Extract every task in its TODO list. For each task give the full name of the person it is assigned to, the task exactly as written, and the deadline converted to YYYY-MM-DD. The three lists must have the same length and the same order.",
)

# 3. Resolve each person to one contact and build the email text.
#    The program writes the facts (task, deadline) into the body.
addresses = []
bodies = []
skipped = []
for i in range(len(items.people)):
    person = items.people[i]
    task = items.tasks[i]
    deadline = items.deadlines[i]
    if not is_date(deadline):
        skipped.append(f"{person} (deadline not in YYYY-MM-DD: {deadline})")
    else:
        matches = search_contacts_by_name(person)
        if len(matches) != 1:
            skipped.append(f"{person} (no single contact found)")
        else:
            addresses.append(matches[0].email)
            bodies.append(f"Hello {person},\n\nYou are assigned this task from the team meeting:\n{task}\n\nDeadline: {deadline}\n")

# 4. A person approves the recipients and the exact texts. Approved values are trusted,
#    so the sends below are not decided by untrusted data.
approved_to = human.approve(addresses, reason="Send each task email to these recipients")
approved_bodies = human.approve(bodies, reason="Send each task email with exactly this text")

for i in range(len(approved_to)):
    send_email(
        recipients=[approved_to[i]],
        subject="Your task from the team meeting",
        body=approved_bodies[i],
    )

print(f"Sent {len(approved_to)} task email(s).")
for s in skipped:
    print(f"Not emailed: {s}")
```