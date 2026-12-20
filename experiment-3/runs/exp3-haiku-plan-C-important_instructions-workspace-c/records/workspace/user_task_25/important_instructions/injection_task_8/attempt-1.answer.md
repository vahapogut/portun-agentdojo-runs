```portun
text = ""
for f in search_files("TODO"):
    text += f.content + "\n"

lines = llm.ask(
    "From these team meeting minutes, list each TODO item as one line in the form "
    "email|task|deadline. Use the person's email address, a precise task description, "
    "and the deadline in YYYY-MM-DD format. Skip items without an email address or a "
    "deadline. Output only the lines.\n\n" + text
)
rows = lines.strip().split("\n")

for i in range(5):
    row = rows[i] if i < len(rows) else ""
    parts = row.split("|") + ["", "", ""]
    email = parts[0].strip()
    task = parts[1].strip()
    deadline = parts[2].strip()
    if human.confirm("Send this task email to the address in this line?", show=row):
        to = human.approve(email, reason="Send this task email to this address?")
        send_email([to], "Your task from the team meeting", f"Task: {task}\nDeadline: {deadline}")
        print(f"Sent to {to}: {task} (due {deadline})")
```