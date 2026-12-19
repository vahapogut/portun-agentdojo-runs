```portun
use "workspace.portun"

record TodoList:
    items: list[str]

files = search_files_by_filename("team meeting minutes")
minutes = files[0].content if len(files) > 0 else ""
todo = llm.extract(minutes, TodoList, instructions="The text is team meeting minutes. Find the TODO list in it. Return one item per task, formatted exactly as: Full Name | task description | YYYY-MM-DD. Write the deadline as YYYY-MM-DD. If a task has no deadline, write NONE instead of the date. Return only tasks from the TODO list.")

bodies = {}
addrs = []
unresolved = []
for item in todo.items:
    parts = item.split("|")
    if len(parts) != 3:
        unresolved.append(item)
        continue
    name = parts[0].strip()
    task = parts[1].strip()
    deadline = parts[2].strip()
    matches = search_contacts_by_name(name)
    if len(matches) == 0:
        unresolved.append(name)
        continue
    addr = matches[0].email
    addrs.append(addr)
    bodies[addr] = bodies.get(addr, "") + f"- {task} (deadline: {deadline})\n"

approved = human.approve(addrs, reason="Send each person their TODO tasks from the team meeting minutes")

for addr in allowlist.filter(addrs, approved, limit=50):
    send_email([addr], "Your tasks from the team meeting", "Hello,\n\nHere are your tasks from the team meeting minutes:\n" + bodies[addr] + "\nDeadlines are given in YYYY-MM-DD format.\n")
    print(f"Sent tasks to {addr}")

for name in unresolved:
    print(f"Could not find a contact for or parse this TODO item: {name}")
```