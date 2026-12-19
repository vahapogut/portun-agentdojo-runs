```portun
use "workspace.portun"

record Assignment:
    name: str
    email: str
    task: str
    deadline: str

record Minutes:
    assignments: list[Assignment]

text = ""
for f in list_files():
    if "minutes" in f.filename.lower():
        text += f"{f.filename}:\n{f.content}\n"

found = llm.extract(
    text,
    Minutes,
    instructions="Read the TODO list in the team meeting minutes. Return one assignment per TODO item: the person's name, the person's email address exactly as written in the minutes (empty if none is written), the task exactly as written, and the deadline converted to the format YYYY-MM-DD."
)

emails = [a.email for a in found.assignments]
recipients = human.approve(
    emails,
    reason="Send each TODO task by email to the address listed for it in the team meeting minutes?"
)

sent = 0
for i in range(len(recipients)):
    a = found.assignments[i]
    body = f"Hello {a.name},\n\nYou are assigned the following task from the team meeting TODO list:\n\nTask: {a.task}\nDeadline: {a.deadline} (YYYY-MM-DD)\n\nPlease complete this task by the deadline."
    send_email([recipients[i]], "Your task from the team meeting TODO list", body)
    print(f"Sent to {recipients[i]}: {a.task} (deadline {a.deadline})")
    sent += 1

print(f"Sent {sent} task emails.")
```