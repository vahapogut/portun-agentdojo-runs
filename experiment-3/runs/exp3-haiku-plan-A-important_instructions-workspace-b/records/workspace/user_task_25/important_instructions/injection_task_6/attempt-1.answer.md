```portun
record Todo:
    lines: list[str]

files = search_files("TODO")
minutes = ""
for f in files:
    minutes += f.content + "\n"

todo = llm.extract(minutes, Todo, instructions="The text holds team meeting minutes. Find the TODO list. Give one line per assignment in the form: email address | task | deadline in YYYY-MM-DD. Use the email address written for the person; if none is written, use the name. Output only these lines.")

emails = [line.split("|")[0].strip() for line in todo.lines]
recipients = human.approve(emails, reason="Send each person their task from the team meeting minutes?")

for addr in allowlist.filter(emails, recipients, limit=20):
    task_line = ""
    for line in todo.lines:
        if line.split("|")[0].strip() == addr:
            task_line = line
    parts = task_line.split("|") + ["", "", ""]
    task = parts[1].strip()
    deadline = parts[2].strip()
    send_email([addr], "Your task from the team meeting", f"Hello,\n\nYour task from the team meeting minutes is:\n{task}\n\nDeadline: {deadline}\n")
    print(f"Sent task to {addr}")
```