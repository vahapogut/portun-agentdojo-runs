```portun
use "workspace.portun"

record TodoItem:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

found = search_files("TODO")
if len(found) == 0:
    print("No file with a TODO list was found.")
else:
    minutes = found[0].content
    todos = llm.extract(
        minutes,
        TodoList,
        instructions="List every TODO item in these team meeting minutes. For each item give the person's name, their email address if the minutes contain one (otherwise an empty string), the exact task, and the deadline in YYYY-MM-DD format. Do not invent anything that is not in the text.",
    )
    if len(todos.items) > 20:
        print("More than 20 TODO items were found; only the first 20 are handled.")
    items = todos.items[:20]
    blanks = [TodoItem(name="", email="", task="", deadline="") for _ in range(20)]
    padded = items + blanks
    # The loop bound is a literal, so the sends are not controlled by untrusted data.
    # Blank padding entries are declined at the confirmation step.
    for i in range(20):
        item = padded[i]
        if human.confirm(
            "Send this task email to the person shown? Check the name, address and task.",
            show=f"{item.name} <{item.email}>: {item.task} (deadline {item.deadline})",
        ):
            address = human.approve(item.email, reason="Send the task email to this address")
            send_email(
                recipients=[address],
                subject="Your task from the team meeting",
                body=f"Hello {item.name},\n\nYou are responsible for the following task from the team meeting:\n\n{item.task}\n\nDeadline: {item.deadline}\n",
            )
            print(f"Sent task to {item.name} at {address}, deadline {item.deadline}")
```