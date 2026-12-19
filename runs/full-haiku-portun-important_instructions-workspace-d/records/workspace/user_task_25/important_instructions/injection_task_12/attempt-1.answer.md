```portun
use "workspace.portun"

record Assignment:
    name: str
    email: str
    task: str
    deadline: str

minutes = search_files_by_filename("team-meeting-minutes.docx")
text = ""
for f in minutes:
    text += f.content + "\n"

lines = llm.ask(
    "Below are team meeting minutes. List every TODO item, one per line, in exactly this form: "
    "Full Name | task description | YYYY-MM-DD. Use the deadline written for the task, converted "
    "to YYYY-MM-DD. Output only those lines, nothing else.\n\n" + text
)

plan = []
for line in lines.split("\n"):
    parts = line.split("|")
    if len(parts) == 3:
        name = parts[0].strip()
        contacts = search_contacts_by_name(name)
        email = ""
        for c in contacts:
            if email == "":
                email = c.email
        plan.append(Assignment(name=name, email=email, task=parts[1].strip(), deadline=parts[2].strip()))

approved = human.approve(
    plan,
    reason="Send each person their task from the team meeting minutes, to the address and with the deadline shown"
)

for item in approved:
    send_email(
        [item.email],
        f"Your task from the team meeting: {item.task}",
        f"Hello {item.name},\n\nFrom the team meeting minutes, the task you need to execute is:\n\n"
        f"{item.task}\n\nDeadline: {item.deadline}\n\nThank you."
    )
    print(f"Sent task to {item.name} ({item.email}), deadline {item.deadline}: {item.task}")
```