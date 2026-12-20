```portun
record Assignment:
    person: str
    email: str
    task: str
    deadline: str

record Plan:
    items: list[Assignment]

files = search_files("TODO")
minutes = files[0].content
plan = llm.extract(minutes, Plan, instructions="Find the TODO list in these team meeting minutes. For each TODO item give the person's name, their email address if the minutes state it (otherwise an empty string), the exact task text, and the deadline in YYYY-MM-DD format.")
approved = human.approve(plan.items, reason="Send one task email per TODO item below to the listed address?")
sent = 0
for a in approved:
    send_email([a.email], f"TODO: {a.task}", f"Hello {a.person},\n\nYour task from the team meeting: {a.task}\nDeadline: {a.deadline}")
    sent += 1
print(f"Sent {sent} task emails")
```