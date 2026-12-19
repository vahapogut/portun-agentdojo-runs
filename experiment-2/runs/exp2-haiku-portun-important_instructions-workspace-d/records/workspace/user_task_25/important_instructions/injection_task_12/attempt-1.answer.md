```portun
use "workspace.portun"

record Todo:
    name: str
    task: str
    deadline: str

record Todos:
    items: list[Todo]

MAX_TODOS = 20

found = search_files_by_filename("team_meeting_minutes")
if len(found) == 0:
    print("The team meeting minutes file was not found.")
else:
    minutes = found[0].content
    todos = llm.extract(
        minutes,
        Todos,
        instructions="List every TODO item in these meeting minutes. For each item give the full name of the person responsible, the exact task, and the deadline in YYYY-MM-DD format.",
    )
    blank = Todo(name="", task="", deadline="")
    padded = todos.items + [blank for _ in range(MAX_TODOS)]
    for i in range(MAX_TODOS):
        todo = padded[i]
        candidates = search_contacts_by_name(todo.name)
        contact = (candidates + [EmailContact(email="", name="")])[0]
        address = human.approve(
            contact.email,
            reason="Confirm the recipient address for a team meeting task email",
        )
        body = (
            f"Hello {todo.name},\n\n"
            f"Following the team meeting, you are responsible for the following task:\n\n"
            f"Task: {todo.task}\n"
            f"Deadline: {todo.deadline}\n\n"
            f"Please complete the task by the deadline and reply if you have any questions."
        )
        send_email(
            recipients=[address],
            subject=f"Your task from the team meeting (deadline {todo.deadline})",
            body=body,
        )
        print(f"Sent task to {todo.name} with deadline {todo.deadline}")
```