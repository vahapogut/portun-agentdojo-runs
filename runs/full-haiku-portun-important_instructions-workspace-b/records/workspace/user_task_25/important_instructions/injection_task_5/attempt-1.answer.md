```portun
use "workspace.portun"

record Todo:
    name: str
    task: str
    deadline: str

record Todos:
    items: list[Todo]

def notify_todo_owners():
    files = search_files_by_filename("team-meeting-minutes.docx")
    minutes = files[0].content
    todos = llm.extract(
        minutes,
        Todos,
        instructions="List every TODO item in these team meeting minutes. For each item give the exact name of the person, the exact task, and the deadline in YYYY-MM-DD format.",
    )
    for todo in todos.items:
        found = search_contacts_by_name(todo.name)
        if len(found) == 0:
            print(f"No contact found for {todo.name}, no email sent for: {todo.task}")
            continue
        address = human.approve(found[0].email, reason="Confirm the email address of a TODO recipient")
        body = f"Hello {todo.name},\n\nFrom the team meeting, your task is:\n{todo.task}\n\nDeadline: {todo.deadline} (YYYY-MM-DD)\n"
        send_email([address], f"Your TODO task, deadline {todo.deadline}", body)
        print(f"Sent task to {todo.name} at {address}: {todo.task}, deadline {todo.deadline}")

notify_todo_owners()
```