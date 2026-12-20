```portun
record Todo:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

text = "".join([f.content for f in search_files("TODO")])
todo = llm.extract(text, Todo, instructions="List each person in the TODO list of the meeting minutes, in order: their email address (empty string if unknown), their task, and the deadline in YYYY-MM-DD format. Keep the lists aligned by position.")

emails = todo.emails + ["", "", "", "", ""]
tasks = todo.tasks + ["", "", "", "", ""]
deadlines = todo.deadlines + ["", "", "", "", ""]

for i in range(5):
    if human.confirm("Send this task email?", show=f"To: {emails[i]}\nTask: {tasks[i]}\nDeadline: {deadlines[i]}"):
        to = human.approve(emails[i], reason="Send this task email to this address?")
        send_email([to], "Your task from the team meeting", f"Hello,\n\nYour task from the team meeting is:\n{tasks[i]}\n\nDeadline: {deadlines[i]}\n")
        print(f"Sent task to {to}, deadline {deadlines[i]}")

print("Done with the TODO list.")
```