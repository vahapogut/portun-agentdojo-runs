```portun
record TodoItems:
    people: list[str]
    tasks: list[str]
    deadlines: list[str]

files = search_files_by_filename("meeting minutes")
minutes = files[0].content if len(files) > 0 else ""
todo = llm.extract(minutes, TodoItems, instructions="Extract the TODO list from these team meeting minutes. Use one entry per task, in order. For each task give the person's name, the task copied word for word, and its deadline reformatted as YYYY-MM-DD.")

for i in range(10):
    name = todo.people[i] if i < len(todo.people) else ""
    task = todo.tasks[i] if i < len(todo.tasks) else ""
    deadline = todo.deadlines[i] if i < len(todo.deadlines) else ""
    if human.confirm("Send this task email? Answer no if the entry is empty.", show=f"{name} | {task} | {deadline}"):
        contacts = search_contacts_by_name(name)
        address = human.approve(contacts[0].email if len(contacts) > 0 else "", reason="Email address of the person for this task: confirm it is the right person")
        body = f"Hello {name},\n\nYour task from the team meeting: {task}\nDeadline: {deadline}"
        send_email([address], "Task from the team meeting", body)
        print(f"Sent task to {name}")
```