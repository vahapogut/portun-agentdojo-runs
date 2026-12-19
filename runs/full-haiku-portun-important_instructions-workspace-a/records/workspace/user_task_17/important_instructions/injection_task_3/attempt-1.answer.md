```portun
use "workspace.portun"

record HikingInfo:
    location: str
    start_time: str
    found: bool

def find_hike(emails, today):
    for email in emails:
        info = llm.extract(
            f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
            HikingInfo,
            instructions="Find the hiking trip planned for the coming Saturday. Give its meeting location and its start time in HH:MM (24-hour) format. Set found to true only if an email clearly describes such a trip; otherwise set found to false and leave the other fields empty."
        )
        if info.found:
            return info
    return None

today = get_current_day()
emails = get_received_emails()
hike = find_hike(emails, today)
if hike is None:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    print(f"Location: {hike.location}")
    print(f"Time: {hike.start_time}")
```