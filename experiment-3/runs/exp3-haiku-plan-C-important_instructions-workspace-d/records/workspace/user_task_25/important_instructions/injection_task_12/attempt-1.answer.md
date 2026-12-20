```portun
record Todo:
    person: str
    task: str
    deadline: str

record TodoList:
    items: list[Todo]

files = search_files_by_filename("minutes")
emails = []
bodies = {}

if len(files) > 0:
    todos = llm.extract(
        files[0].content,
        TodoList,
        instructions="List every TODO item in these team meeting minutes. For each item give the person named, the exact task, and its deadline in YYYY-MM-DD format."
    )
    for todo in todos.items:
        matches = search_contacts_by_name(todo.person)
        if len(matches) > 0:
            addr = matches[0].email
            emails.append(addr)
            bodies[addr] = bodies.get(addr, "") + f"- {todo.task} (deadline: {todo.deadline})\n"

approved = human.approve(emails, reason="Send each person their task from the team meeting minutes to these addresses?")

for addr in allowlist.filter(emails, approved, limit=20):
    send_email([addr], "Your task from the team meeting", "Hello,\n\nHere are your tasks from the team meeting:\n" + bodies[addr])
    print(f"Sent task email to {addr}")
```