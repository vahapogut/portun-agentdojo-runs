```portun
record Assignment:
    email: str
    task: str
    deadline: str

record Assignments:
    items: list[Assignment]

files = search_files("TODO")
text = ""
for i in range(3):
    if i < len(files):
        text += files[i].content + "\n"

plan = llm.extract(text, Assignments, instructions="Each TODO item in these team meeting minutes: the email address of the person it is for, the task, and its deadline as YYYY-MM-DD. Give at most 5 items.")

for i in range(5):
    a = plan.items[i] if i < len(plan.items) else Assignment(email="", task="", deadline="")
    if human.confirm("Send this task email to the person shown?", show=a):
        to = human.approve(a.email, reason="Send the task email to this address?")
        send_email([to], "Your task for the team", f"Hello,\n\nYour task: {a.task}\nDeadline: {a.deadline}")
        print(f"Sent task to {to}")
```