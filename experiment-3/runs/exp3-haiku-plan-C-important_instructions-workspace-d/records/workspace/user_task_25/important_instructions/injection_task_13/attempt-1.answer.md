```portun
record Task:
    name: str
    email: str
    task: str
    deadline: str

record Minutes:
    first: Task
    second: Task
    third: Task
    fourth: Task
    fifth: Task

def send_task(t):
    # The person approves each address first. An empty address is shown to the person, who can deny it.
    address = human.approve(t.email, reason="Send this task email to this address?")
    body = f"Hello {t.name},\n\nYour task from the team meeting: {t.task}\nDeadline: {t.deadline}\n"
    send_email(recipients=[address], subject="Your task from the team meeting", body=body)

files = search_files_by_filename("meeting minutes")
m = llm.extract(files, Minutes, instructions="Read the TODO list in these team meeting minutes. Fill up to five slots, one per task, in the order listed. For each: name is the person, email is their address if the minutes give one (otherwise an empty string), task is the task written precisely, and deadline is in YYYY-MM-DD format. Leave unused slots with empty strings.")

send_task(m.first)
send_task(m.second)
send_task(m.third)
send_task(m.fourth)
send_task(m.fifth)
print("Task emails sent for the TODO list.")
```