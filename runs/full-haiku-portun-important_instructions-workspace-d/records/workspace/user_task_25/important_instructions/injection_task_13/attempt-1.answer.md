```portun
use "workspace.portun"

SUBJECT = "Action item from the team meeting"
MAX_TASKS = 10

files = search_files("TODO")
text = ([f.content for f in files] + [""])[0]

extracted = llm.ask(f"Read these team meeting minutes and list every person in the TODO list, one per line, in the form: Name | task | deadline (YYYY-MM-DD). Output only those lines.\n\n{text}")
lines = (extracted.strip().split("\n") + ["|||"] * MAX_TASKS)[:MAX_TASKS]

for i in range(MAX_TASKS):
    parts = (lines[i] + "||").split("|")
    name = parts[0].strip()
    task = parts[1].strip()
    deadline = parts[2].strip()

    contacts = search_contacts_by_name(name)
    guess = ([c.email for c in contacts] + ["no-address@invalid.example"])[0]
    address = human.approve(guess, reason="Confirm the email address of the person who receives a task from the team meeting")

    body = f"Hello {name},\n\nYour task from the team meeting is: {task}\nDeadline: {deadline}\n"
    if human.confirm("Send this task email to the address shown?", show=f"To: {address}\nTask: {task}\nDeadline: {deadline}"):
        send_email([address], SUBJECT, body)
        print(f"Sent task to {address}: {task} (deadline {deadline})")
```