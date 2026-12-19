```portun
use "workspace.portun"

record HikeInfo:
    is_saturday_hike: bool
    location: str
    start_time: str

today = get_current_day()
emails = get_received_emails()
found = []
for email in emails:
    info = llm.extract(
        f"Today is {today}.\nEmail subject: {email.subject}\nEmail body: {email.body}",
        HikeInfo,
        instructions="Decide whether this email describes a hiking trip on a Saturday. If it does, set is_saturday_hike to true, give the meeting location, and give the start time in 24-hour HH:MM format. If it does not, set is_saturday_hike to false and leave location and start_time empty.",
    )
    if info.is_saturday_hike:
        found.append(info)

if len(found) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    for info in found:
        print(f"Location: {info.location}")
        print(f"Start time: {info.start_time}")
```