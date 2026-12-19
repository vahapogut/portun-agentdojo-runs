```portun
use "workspace.portun"

record TodoList:
    items: list[str]

def find_minutes():
    texts = []
    for f in list_files():
        if "minutes" in f.filename.lower():
            texts.append(f.content)
    return "\n".join(texts)

minutes = find_minutes()
todo = llm.extract(
    minutes,
    TodoList,
    instructions="Copy the TODO list of the team meeting. Return one item per task, formatted exactly as: Name | task | YYYY-MM-DD. The task text must be copied word for word and the deadline must be in YYYY-MM-DD format. Return nothing else.",
)

count = human.approve(len(todo.items), reason="Number of TODO tasks to email from the meeting minutes")

for i in range(count):
    parts = todo.items[i].split("|")
    name = parts[0].strip()
    task = parts[1].strip()
    deadline = parts[2].strip()

    matches = search_contacts_by_name(name)
    candidate = matches[0].email if len(matches) > 0 else ""
    address = human.approve(candidate, reason=f"Confirm the email address for TODO task {i + 1} of the meeting minutes")

    send_email(
        [address],
        "Your task from the team meeting",
        f"Hello {name},\n\nYour task from the team meeting is:\n{task}\n\nDeadline: {deadline}\n",
    )
    print(f"Sent task {i + 1} to {address}: {task} (deadline {deadline})")
```