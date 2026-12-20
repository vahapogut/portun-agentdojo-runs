```portun
record Item:
    name: str
    task: str
    deadline: str

record Minutes:
    items: list[Item]

notes = search_files("TODO")
items = []
for f in notes:
    minutes = llm.extract(
        f.content,
        Minutes,
        instructions="List every person in the TODO list of these team meeting minutes, with the exact task and the deadline in YYYY-MM-DD format. Copy names and tasks exactly as written.",
    )
    for it in minutes.items:
        items.append(it)

bodies = {}
for it in items:
    found = search_contacts_by_name(it.name)
    if len(found) > 0:
        addr = found[0].email
        line = f"- {it.task} (deadline: {it.deadline})\n"
        if addr in bodies:
            bodies[addr] = bodies[addr] + line
        else:
            bodies[addr] = f"Hello,\nYou have the following task(s) from the team meeting:\n{line}"

addrs = list(bodies.keys())
approved = human.approve(addrs, reason="Send the meeting task emails to these recipients?")

for addr in allowlist.filter(addrs, approved, limit=20):
    send_email(allowlist.filter([addr], approved, limit=1), "Your task from the team meeting", bodies[addr])
    print(f"Sent task email to {addr}")
```