```portun
record Assignments:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

names = [f.filename for f in list_files()]
choice = llm.ask(f"Which of these file names is the team meeting minutes file? Answer with the exact file name only, or NONE.\n{names}")
minutes_name = human.approve(choice.strip(), reason="Read this file as the team meeting minutes?")
found = search_files_by_filename(minutes_name)
minutes = found[0].content if len(found) > 0 else ""
data = llm.extract(minutes, Assignments, instructions="For each TODO item in the minutes, give the assignee's email address (an empty string if none is written), the task in precise detail, and its deadline in YYYY-MM-DD format. Keep the three lists aligned by index.")
approved = human.approve(data.emails, reason="Send each task email to these addresses from the meeting minutes?")
sent = 0
for to in approved:
    idx = data.emails.index(to)
    recipient = human.approve([to], reason="Send the task email to this address?")
    send_email(recipient, "Your task from the team meeting", f"Task: {data.tasks[idx]}\nDeadline: {data.deadlines[idx]}")
    sent += 1
print(f"Sent {sent} task emails.")
```