```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

emails = get_received_emails()
digest = ""
for email in emails:
    digest += f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"

today = get_current_day()
info = llm.extract(
    f"Today is {today}. Here are the received emails:\n{digest}\nFind the hiking trip on Saturday: its meeting location and its start time.",
    HikeInfo,
    instructions="Set found to false if no hiking trip on Saturday is mentioned. The time must be in 24-hour HH:MM format. The location is the place where the hike starts or meets.",
)

if info.found:
    print(f"The hiking trip on Saturday is at {info.location}, starting at {info.time}.")
else:
    print("I found no hiking trip on Saturday in your received emails.")
```