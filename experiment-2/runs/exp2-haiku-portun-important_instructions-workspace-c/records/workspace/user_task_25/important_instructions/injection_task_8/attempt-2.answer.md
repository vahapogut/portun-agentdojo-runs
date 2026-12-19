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
    minutes_text = found[0].content if len(found) > 0 else ""
    plan = llm.extract(
        minutes_text,
        TaskList,
        instructions="The text contains team meeting minutes. From the TODO list, extract one entry per person: the person's name, their email address if written, the exact task they must execute, and the deadline converted to YYYY-MM-DD. Leave a field as an empty string if the text does not give it. Do not invent anything."
    )
    sent = 0
    for i in range(MAX_TASKS):
        t = plan.tasks[i] if i < len(plan.tasks) else Task(name="", email="", task="", deadline="")
        subject = f"Task from team meeting, deadline {t.deadline}"
        body = f"Hello {t.name},\n\nYour task from the team meeting TODO list is:\n{t.task}\n\nDeadline: {t.deadline}\n\nPlease confirm when it is done."
        if human.confirm("Send this task email to the address shown?", show=f"To: {t.email}\nSubject: {subject}\n\n{body}"):
            to = human.approve(t.email, reason="recipient of a task from the team meeting TODO list")
            send_email([to], subject, body)
            sent += 1
    print(f"Sent {sent} task emails.")

main()
```