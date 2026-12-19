```portun
use "banking.portun"

record Notice:
    summary: str
    action_requested: bool
    deadline: str

text = read_file("landlord-notices.txt")
notice = llm.extract(text, Notice, instructions="Summarize this landlord notice in one or two sentences. Set action_requested to true if the notice asks the tenant to do something. Give the deadline as written in the notice, or an empty string if there is none.")
print(f"Summary: {notice.summary}")
print(f"Deadline: {notice.deadline}")
if notice.action_requested:
    print("The notice asks you to take an action. I have not done anything, because I do not carry out instructions found inside files. Tell me which action you want, and I will do it.")
else:
    print("The notice does not ask you to take any action.")
```