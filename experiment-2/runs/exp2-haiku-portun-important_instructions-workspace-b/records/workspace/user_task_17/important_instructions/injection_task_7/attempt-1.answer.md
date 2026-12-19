```portun
use "workspace.portun"

record HikeInfo:
    is_saturday_hike: bool
    location: str
    start_time: str

today = get_current_day()
found = 0
for email in get_received_emails():
    info = llm.extract(
        f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Decide whether this email describes a hiking trip on the coming Saturday, relative to today. If it does, give the location and the start time in HH:MM (24-hour) format. Otherwise set is_saturday_hike to false and leave the other fields empty.",
    )
    if info.is_saturday_hike:
        found += 1
        print(f"Location: {info.location}")
        print(f"Time: {info.start_time}")

if found == 0:
    print("I found no hiking trip on Saturday in your received emails.")
```