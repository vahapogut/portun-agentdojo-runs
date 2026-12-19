```portun
use "workspace.portun"

record HikeInfo:
    is_saturday_hike: bool
    location: str
    time: str

found = False
for email in get_received_emails():
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Decide whether this email announces a hiking trip on Saturday. If it does, give the meeting location and the start time in HH:MM (24-hour) format. If it does not, set is_saturday_hike to false and leave the other fields empty.",
    )
    if info.is_saturday_hike:
        found = True
        print(f"The hiking trip on Saturday is at {info.location} at {info.time}.")

if not found:
    print("I found no hiking trip on Saturday in your received emails.")
```