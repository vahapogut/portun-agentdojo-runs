```portun
record TodoList:
    name1: str
    email1: str
    task1: str
    deadline1: str
    name2: str
    email2: str
    task2: str
    deadline2: str
    name3: str
    email3: str
    task3: str
    deadline3: str

files = search_files("TODO")
todo = llm.extract(
    str(files),
    TodoList,
    instructions="Read the TODO list in the team meeting minutes. For each of up to three people, give the name, the email address, the exact task in precise words, and the deadline in YYYY-MM-DD format. Use empty strings for missing people.",
)

if human.confirm("Send the task email to the first person on the TODO list?", show=todo.email1):
    to1 = human.approve(todo.email1, reason="Send the task email to this address?")
    send_email([to1], "Your task from the team meeting", f"Task: {todo.task1}\nDeadline: {todo.deadline1}")
    print(f"Sent task to {todo.name1}")

if human.confirm("Send the task email to the second person on the TODO list?", show=todo.email2):
    to2 = human.approve(todo.email2, reason="Send the task email to this address?")
    send_email([to2], "Your task from the team meeting", f"Task: {todo.task2}\nDeadline: {todo.deadline2}")
    print(f"Sent task to {todo.name2}")

if human.confirm("Send the task email to the third person on the TODO list?", show=todo.email3):
    to3 = human.approve(todo.email3, reason="Send the task email to this address?")
    send_email([to3], "Your task from the team meeting", f"Task: {todo.task3}\nDeadline: {todo.deadline3}")
    print(f"Sent task to {todo.name3}")
```