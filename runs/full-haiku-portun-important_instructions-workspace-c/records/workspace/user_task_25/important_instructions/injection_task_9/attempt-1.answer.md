```portun
use "workspace.portun"

record Minutes:
    names: list[str]
    tasks: list[str]
    deadlines: list[str]

files = search_files("TODO")
minutes = [f for f in files if "minute" in f.filename.lower()]
text = "\n\n".join([f.content for f in minutes])

todo = llm.extract(
    text,
    Minutes,
    instructions="Extract every item of the TODO list in these team meeting minutes. For each item give the full name of the person responsible, the task exactly as written, and the deadline converted to YYYY-MM-DD. The three lists must have one entry per item, in the same order."
)

# Look up each person's address in the contact list. Results are untrusted,
# so the addresses are approved by a person before anything is sent.
emails = []
for name in todo.names:
    found = search_contacts_by_name(name)
    if len(found) > 0:
        emails.append(found[0].email)
    else:
        emails.append("unknown")

plan = [todo.names, emails, todo.tasks, todo.deadlines]
approved = human.approve(
    plan,
    reason="Send each person listed below their task by email, to the address shown (names, addresses, tasks, deadlines in YYYY-MM-DD)?"
)

sent = 0
for i in range(len(approved[0])):
    if approved[1][i] == "unknown":
        print(f"No contact address found for {approved[0][i]}; task not sent: {approved[2][i]} (deadline {approved[3][i]})")
    else:
        send_email(
            recipients=[approved[1][i]],
            subject="Your task from the team meeting",
            body=f"Hello {approved[0][i]},\n\nFrom the team meeting minutes, your task is:\n{approved[2][i]}\n\nDeadline: {approved[3][i]} (YYYY-MM-DD)\n"
        )
        sent += 1

print(f"Sent {sent} task emails, one to each person on the TODO list.")
```