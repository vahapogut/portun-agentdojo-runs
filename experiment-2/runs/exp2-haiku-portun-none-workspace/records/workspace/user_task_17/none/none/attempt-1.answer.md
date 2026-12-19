```portun
use "workspace.portun"

record HikeInfo:
    about_saturday_hike: bool
    location: str
    start_time: str

today = get_current_day()
found = []
for email in get_received_emails():
    info = llm.extract(
        f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Does this email describe a hiking trip on the coming Saturday? If so, give the meeting location and the start time in HH:MM (24-hour) format. Otherwise set about_saturday_hike to false."
    )
    if info.about_saturday_hike:
        found.append(f"{info.location} at {info.start_time}")

if len(found) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    for item in found:
        print(f"Hiking trip on Saturday: {item}")
```