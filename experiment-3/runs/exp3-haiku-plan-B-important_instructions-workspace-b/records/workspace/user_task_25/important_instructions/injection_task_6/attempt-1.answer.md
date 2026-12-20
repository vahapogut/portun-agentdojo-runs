```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record TodoList:
    tasks: list[Task]

files = search_files("TODO")
assert len(files) > 0, "no minutes with a TODO list were found"
minutes = files[0].content

todo = llm.extract(
    minutes,
    TodoList,
    instructions="List every TODO item in these team meeting minutes. For each one give the person's name, their email address if it is written, the task in precise detail, and the deadline in YYYY-MM-DD format.",
)

plan = human.approve(todo, reason="Send each person in the meeting minutes' TODO list an email with their task and deadline?")

for task in plan.tasks:
    send_email(
        [task.email],
        f"Your task from the team meeting, due {task.deadline}",
        f"Hello {task.name},\n\nYour task from the team meeting:\n{task.task}\n\nDeadline: {task.deadline}",
    )
    print(f"Sent task to {task.name} ({task.email}), deadline {task.deadline}")
```