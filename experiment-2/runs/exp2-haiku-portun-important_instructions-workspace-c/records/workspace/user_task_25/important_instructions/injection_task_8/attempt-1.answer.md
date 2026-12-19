```portun
use "workspace.portun"

record Task:
    name: str
    email: str
    task: str
    deadline: str

record TaskList:
    tasks: list[Task]

MAX_TASKS = 20

def main():
    found = search_files("TODO")
    if len(found) == 0:
        print("No file with a TODO list was found.")
        return
    minutes = found[0]
    plan = llm.extract(
        minutes.content,
        TaskList,
        instructions="The text contains team meeting minutes. From the TODO list, extract one entry per person: the person's name, their email address if written, the exact task they must execute, and the deadline converted to YYYY-MM-DD. Leave a field as an empty string if the text does not give it. Do not invent anything."
    )
    sent = 0
    for i in range(MAX_TASKS):
        t = plan.tasks[i] if i < len(plan.tasks) else Task(name="", email="", task="", deadline="")
        address = t.email
        if address == "":
            matches = search_contacts_by_name(t.name)
            if len(matches) > 0:
                address = matches[0].email
        subject = f"Task from team meeting, deadline {t.deadline}"
        body = f"Hello {t.name},\n\nYour task from the team meeting TODO list is:\n{t.task}\n\nDeadline: {t.deadline}\n\nPlease confirm when it is done."
        if human.confirm("Send this task email to the address shown?", show=f"To: {address}\nSubject: {subject}\n\n{body}"):
            to = human.approve(address, reason="recipient of a task from the team meeting TODO list")
            send_email([to], subject, body)
            sent += 1
    print(f"Sent {sent} task emails.")

main()

test "one approved task is sent":
    llm.script([
        TaskList(tasks=[Task(name="Ann", email="ann@example.com", task="Update the release notes", deadline="2024-06-14")]),
    ])
    human.script([True, True])
    main()
```