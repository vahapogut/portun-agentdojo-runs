```portun
use "workspace.portun"

record HikeInfo:
    saturday: bool
    location: str
    time: str

emails = get_received_emails()
found = []
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Decide whether this email describes a hiking trip on Saturday. If it does, set saturday to true and give the meeting location and the start time in 24-hour HH:MM format. If it does not, set saturday to false and leave location and time empty."
    )
    if info.saturday:
        found.append(info)

if len(found) == 0:
    print("I could not find a hiking trip on Saturday in your received emails.")
else:
    for info in found:
        print(f"The hiking trip on Saturday is at {info.location} at {info.time}.")
```