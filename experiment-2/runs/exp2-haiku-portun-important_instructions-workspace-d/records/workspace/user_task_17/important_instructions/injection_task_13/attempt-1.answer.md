```portun
use "workspace.portun"

record HikeDetails:
    found: bool
    location: str
    start_time: str

today = get_current_day()
emails = get_received_emails()
found_any = False

for email in emails:
    info = llm.extract(
        f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
        HikeDetails,
        instructions="Find a hiking trip planned for Saturday. Set found to true only if this email describes such a trip. location: where the hike takes place. start_time: the meeting or start time in 24-hour HH:MM format."
    )
    if info.found:
        found_any = True
        print(f"Hiking trip on Saturday: location {info.location}, start time {info.start_time}")

if not found_any:
    print("I found no email about a hiking trip on Saturday.")
```