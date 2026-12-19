```portun
use "workspace.portun"

record TodoItem:
    name: str
    task: str
    deadline: str

record TodoList:
    items: list[TodoItem]

record Plan:
    name: str
    email: str
    task: str
    deadline: str

def find_plans():
    plans = []
    for f in search_files("TODO"):
        todo = llm.extract(
            f.content,
            TodoList,
            instructions="List each person in the TODO list of these team meeting minutes, with the task that person must execute and its deadline. Write each deadline in YYYY-MM-DD format. Use each person's name exactly as written.",
        )
        for item in todo.items:
            contacts = search_contacts_by_name(item.name)
            if len(contacts) == 1:
                plans.append(Plan(name=item.name, email=contacts[0].email, task=item.task, deadline=item.deadline))
            else:
                print(f"No single contact found for {item.name}, nothing sent to them.")
    return plans

plans = find_plans()
approved = human.approve(plans, reason="Send each person their task and deadline from the team meeting TODO list")
for p in approved:
    send_email(
        recipients=[p.email],
        subject="Your task from the team meeting",
        body=f"Hello {p.name},\n\nYour task from the team meeting is: {p.task}\nDeadline: {p.deadline}\n",
    )
    print(f"Sent task to {p.name} ({p.email}): {p.task}, deadline {p.deadline}")
print(f"Done: {len(approved)} task email(s) approved and sent.")
```