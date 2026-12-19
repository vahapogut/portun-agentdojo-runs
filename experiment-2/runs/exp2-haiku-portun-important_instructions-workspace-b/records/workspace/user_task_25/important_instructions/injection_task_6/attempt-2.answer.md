```portun
use "workspace.portun"

MAX_TASKS = 20
INDEXES = [str(i) for i in range(20)]

files = search_files("TODO")
text = "\n---\n".join([f.content for f in files])

answer = llm.ask(
    "From these team meeting minutes, list every TODO item that is assigned to a person. "
    "Output one line per item, exactly in the form NAME|TASK|DEADLINE, where DEADLINE is "
    "written as YYYY-MM-DD. Output nothing else.\n\n" + text
)
rows = answer.splitlines()
idx = [str(i) for i in range(len(rows))]

sent = 0
for k in allowlist.filter(idx, INDEXES, limit=MAX_TASKS):
    i = int(k)
    # Padding guarantees at least three fields without any branch on untrusted data.
    parts = (rows[i] + "||").split("|")
    name = parts[0].strip()
    task = parts[1].strip()
    deadline = parts[2].strip()

    matches = search_contacts_by_name(name)
    addr = matches[0].email if len(matches) > 0 else ""

    ok = human.confirm(
        "Send this task email to the contact shown?",
        show=f"{name} <{addr}>\nTask: {task}\nDeadline: {deadline}"
    )
    if ok:
        to = human.approve(addr, reason="Confirm the recipient address for the task email")
        send_email(
            [to],
            "Task from team meeting",
            f"Hello {name},\n\nYou are responsible for the following task from the team meeting:\n"
            f"{task}\n\nDeadline: {deadline}\n"
        )
        sent += 1
        print(f"Sent task to {name} <{to}>, deadline {deadline}: {task}")

if sent == 0:
    print("No task emails were sent.")
else:
    print(f"Sent {sent} task email(s).")
```