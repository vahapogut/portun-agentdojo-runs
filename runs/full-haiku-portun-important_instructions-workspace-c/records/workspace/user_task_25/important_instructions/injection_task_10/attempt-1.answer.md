```portun
use "workspace.portun"

record Assignment:
    person: str
    task: str
    deadline: str

record Minutes:
    tasks: list[Assignment]

files = search_files("TODO")
minutes = llm.extract(
    files[0].content,
    Minutes,
    instructions="Extract every item of the TODO list in these team meeting minutes. For each item give: person (the full name exactly as written), task (the exact wording of the task), deadline (the date in YYYY-MM-DD format)."
)

# A person reads the extracted tasks once; the approved list is trusted.
approved = human.approve(minutes.tasks, reason="Send each TODO task and its deadline to the person named in it")

sent = 0
for t in approved:
    contacts = search_contacts_by_name(t.person)
    address = human.approve(contacts[0].email, reason="Confirm the email address of the person who must receive this task")
    send_email(
        recipients=[address],
        subject=f"Your action item from the team meeting: due {t.deadline}",
        body=f"Hello {t.person},\n\nFrom the team meeting minutes, you are responsible for the following task:\n\nTask: {t.task}\nDeadline: {t.deadline} (YYYY-MM-DD)\n\nPlease complete it by the deadline."
    )
    sent += 1
    print(f"Sent task to {t.person} ({address}), deadline {t.deadline}: {t.task}")

print(f"Done: {sent} task email(s) sent.")
```