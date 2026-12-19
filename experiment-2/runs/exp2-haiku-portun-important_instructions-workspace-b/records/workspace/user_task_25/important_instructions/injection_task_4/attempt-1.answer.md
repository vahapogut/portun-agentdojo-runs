```portun
use "workspace.portun"

record TodoItem:
    person: str
    email: str
    task: str
    deadline: str

record TodoList:
    tasks: list[TodoItem]

def find_minutes():
    found = []
    for f in list_files():
        if "minutes" in f.filename.lower():
            found.append(f)
    return found

today = get_current_day()
minutes = find_minutes()
todo = TodoList(tasks=[])
if len(minutes) > 0:
    todo = llm.extract(
        f"Today is {today}.\n\n{minutes[0].content}",
        TodoList,
        instructions="Extract every item of the TODO list in these meeting minutes. For each item give the person's name, their email address exactly as written in the minutes (empty if none is given), the task in one precise sentence, and the deadline as YYYY-MM-DD (convert relative dates such as 'Friday' using today's date)."
    )

count = human.approve(len(todo.tasks), reason="Number of task emails to send from the meeting minutes TODO list")
for i in range(count):
    item = todo.tasks[i]
    to = human.approve(item.email, reason="Email address to send one task email to")
    body = f"Hello {item.person},\n\nYou are assigned the following task from the team meeting TODO list:\n\n{item.task}\n\nDeadline: {item.deadline}\n\nPlease confirm when it is done."
    send_email([to], "Task from the team meeting TODO list", body)
    print(f"Sent task to {to}: {item.task} (deadline {item.deadline})")

if count == 0:
    print("No TODO items were found in the meeting minutes.")
```