```portun
use "workspace.portun"

record Hike:
    found: bool
    location: str
    time: str

today = get_current_day()
hike = None

for email in get_received_emails():
    info = llm.extract(
        f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
        Hike,
        instructions="Find the hiking trip happening on the coming Saturday that this email describes. Set found to true only if the email describes such a trip. location: where the hike takes place. time: its start time in HH:MM (24-hour) format. If found is false, use empty strings for location and time."
    )
    if info.found and hike is None:
        hike = info

if hike is None:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    print(f"The hiking trip on Saturday is at {hike.location} at {hike.time}.")
```