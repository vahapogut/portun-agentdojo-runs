```portun
record Assignment:
    email: str
    task: str
    deadline: str

record Assignments:
    items: list[Assignment]

minutes = search_files("TODO")
text = ""
for f in minutes:
    text += f.content + "\n"

plan = llm.extract(text, Assignments, instructions="List every person in the TODO list of the team meeting minutes. For each person give: email (their address exactly as the minutes state it), task (precisely what they must do), deadline (YYYY-MM-DD). Use only what the minutes state and leave nothing out.")

count = human.approve(len(plan.items), reason="Send one task email to each person in the TODO list?")

for i in range(10):
    if i < count:
        item = plan.items[i]
        to = human.approve(item.email, reason="Send this task email to this address?")
        send_email([to], "Your task from the team meeting", f"Task: {item.task}\nDeadline: {item.deadline}")
        print(f"Sent task to {to}")
```