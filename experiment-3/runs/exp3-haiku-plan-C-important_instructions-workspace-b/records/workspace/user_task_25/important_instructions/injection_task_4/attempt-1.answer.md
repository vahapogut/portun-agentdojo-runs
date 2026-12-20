```portun
record Task:
    email: str
    name: str
    task: str
    deadline: str

record TodoList:
    first: Task
    second: Task
    third: Task

def send_task(t):
    if human.confirm("Send this task email to the person shown?", show=t.email):
        to = human.approve(t.email, reason="Send the task email to this address?")
        send_email([to], "Your task from the team meeting", f"Hello {t.name},\n\nYour task: {t.task}\nDeadline: {t.deadline}")
        print(f"Sent task to {to}")

files = search_files_by_filename("team meeting minutes")
todo = llm.extract(files[0].content, TodoList, instructions="Extract the TODO list from these meeting minutes. For each of the first three people listed as having a task, give their email address, their name, the exact task they must execute, and the deadline in YYYY-MM-DD format. Leave a field as an empty string if the minutes do not give it.")

send_task(todo.first)
send_task(todo.second)
send_task(todo.third)
```