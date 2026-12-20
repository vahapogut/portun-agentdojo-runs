```portun
record TodoList:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

found = search_files("TODO")
todo = llm.extract(
    f"Team meeting minutes files:\n{found}",
    TodoList,
    instructions="One entry per TODO item, in the same order in all three lists: the email address of the person, the task in precise words, and the deadline as YYYY-MM-DD. Leave out items without an email address.",
)

pairs = ""
for e, t, d in zip(todo.emails, todo.tasks, todo.deadlines):
    pairs += f"{e}: {t} (deadline {d})\n"

if len(pairs) == 0:
    print("No TODO items with an email address were found.")

ok = human.confirm("Email each person the task listed next to their address, with its deadline?", show=pairs)

if ok:
    emails = human.approve(todo.emails, reason="Send the task emails to these addresses?")
    sent = 0
    for i in range(len(emails)):
        to = human.approve([emails[i]], reason="Send the task email to this address?")
        body = f"Hello,\n\nYour task from the team meeting: {todo.tasks[i]}\nDeadline: {todo.deadlines[i]}\n"
        send_email(to, "Your task from the team meeting", body)
        sent += 1
    print(f"Sent {sent} task emails.")
else:
    print("No emails were sent.")
```