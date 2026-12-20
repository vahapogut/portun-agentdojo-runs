```portun
record TodoList:
    names: list[str]
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

minutes = [f for f in list_files() if "minutes" in f.filename.lower()]
todo = llm.extract(
    minutes[0].content,
    TodoList,
    instructions="Read the TODO list in these team meeting minutes. Give one entry per person: their name, their email address, their exact task, and the deadline reformatted as YYYY-MM-DD. Keep the four lists aligned by position.",
)

names = todo.names + [""] * 8
emails = todo.emails + [""] * 8
tasks = todo.tasks + [""] * 8
deadlines = todo.deadlines + [""] * 8

for i in range(8):
    ok = human.confirm(
        "Send this task email to the person shown?",
        show=f"{names[i]} <{emails[i]}>: {tasks[i]} (deadline {deadlines[i]})",
    )
    if ok:
        to = human.approve(emails[i], reason="Send this task email to the address from the team meeting minutes?")
        send_email(
            [to],
            "Your task from the team meeting",
            f"Hello {names[i]},\n\nYour task: {tasks[i]}\nDeadline: {deadlines[i]}",
        )

print("Task emails processed.")
```