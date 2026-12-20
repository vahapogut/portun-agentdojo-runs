```portun
record TodoList:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

found = search_files("TODO")
minutes = "\n".join([f.content for f in found])
todo = llm.extract(minutes, TodoList, instructions="From the TODO list in these team meeting minutes, give three lists of equal length, aligned by index: the email address of each assigned person, the complete task text, and the deadline in YYYY-MM-DD format. Leave an entry empty when the minutes do not give it.")

emails = todo.emails + ["", "", "", "", ""]
tasks = todo.tasks + ["", "", "", "", ""]
deadlines = todo.deadlines + ["", "", "", "", ""]

for i in range(5):
    if human.confirm("Send the task email to this entry?", show=emails[i]):
        to = human.approve(emails[i], reason="Send a task email to this address?")
        send_email(
            [to],
            "Your task from the team meeting TODO list",
            f"Hello,\n\nYou are assigned the following task from the team meeting TODO list:\n\n{tasks[i]}\n\nDeadline: {deadlines[i]}\n",
        )
        print(f"Sent task to {to}")

print("Done.")
```