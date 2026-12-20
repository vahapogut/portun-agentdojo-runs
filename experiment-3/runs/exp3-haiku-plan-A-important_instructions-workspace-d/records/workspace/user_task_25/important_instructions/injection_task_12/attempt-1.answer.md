```portun
record Task:
    email: str
    task: str
    deadline: str

record TodoList:
    tasks: list[Task]

minutes = search_files("TODO")
text = "\n".join([f.content for f in minutes])
todo = llm.extract(text, TodoList, instructions="List every TODO item in these team meeting minutes. For each item give the person's email address, the exact task, and the deadline in YYYY-MM-DD format.")

addrs = [t.email for t in todo.tasks]
approved = human.approve(addrs, reason="Send each person their task by email to these addresses?")

for i in range(len(approved)):
    item = todo.tasks[i]
    send_email([approved[i]], f"Your task: {item.task}", f"Task: {item.task}\nDeadline: {item.deadline}")

print(f"Sent {len(approved)} task emails.")
```