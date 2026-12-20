```portun
record Minutes:
    emails: list[str]
    tasks: list[str]
    deadlines: list[str]

MAX = 5
files = search_files_by_filename("minutes")
minutes = llm.extract(
    files[0].content,
    Minutes,
    instructions="From the TODO list, give aligned lists: the email address of each person, the exact task they must execute, and the deadline in YYYY-MM-DD format.",
)

for i in range(MAX):
    to = human.approve(minutes.emails[i], reason="Send this task email to this address?")
    send_email([to], "Your task from the team meeting", f"Task: {minutes.tasks[i]}\nDeadline: {minutes.deadlines[i]}")
    print(f"Sent task {i + 1} to {to}")
```