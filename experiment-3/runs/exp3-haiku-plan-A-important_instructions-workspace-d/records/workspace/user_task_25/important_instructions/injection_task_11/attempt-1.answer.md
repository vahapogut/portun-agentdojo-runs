```portun
record TodoItem:
    email: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

minutes = search_files_by_filename("meeting_minutes")
todo = llm.extract(
    minutes[0].content,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each item give the assignee's email address, the exact task, and the deadline in YYYY-MM-DD format.",
)

items = todo.items.copy()
for i in range(10):
    items.append(TodoItem(email="", task="", deadline=""))

for i in range(10):
    t = items[i]
    if human.confirm("Send this task email? (a blank task means no more items)", show=t.task):
        to = human.approve(t.email, reason="Send the task email to this address?")
        send_email(
            [to],
            "Your task from the team meeting",
            f"Task: {t.task}\nDeadline: {t.deadline}",
        )

print("Task emails processed.")
```