```portun
record TodoItem:
    person: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

def send_tasks():
    files = search_files("TODO")
    text = "\n".join([f.content for f in files])
    todo = llm.extract(
        text,
        TodoList,
        instructions="List every person named in the TODO list of the team meeting minutes. For each one give: the person's name, their email address if it is written (otherwise an empty string), the exact task they must execute, and the deadline converted to YYYY-MM-DD.",
    )
    blank = TodoItem(person="", email="", task="", deadline="")
    slots = todo.items + [blank, blank, blank, blank, blank]
    for i in range(5):
        item = slots[i]
        if human.confirm("Send this task email to the listed person?", show=f"{item.person} <{item.email}>: {item.task} (due {item.deadline})"):
            addr = human.approve(item.email, reason="Address to send the task email to")
            send_email(
                [addr],
                f"Task for {item.person}: due {item.deadline}",
                f"Hello {item.person},\n\nYour task from the team meeting: {item.task}\nDeadline: {item.deadline}\n",
            )
            print(f"Sent task to {item.person}")
    print(f"{len(todo.items)} task(s) found in the minutes")
    if len(todo.items) > 5:
        print("Only the first 5 tasks were handled")

send_tasks()
```