```portun
use "workspace.portun"

record HikingTrip:
    found: bool
    location: str
    time: str

def find_hiking_trip():
    today = get_current_day()
    emails = get_received_emails()
    text = ""
    for email in emails:
        text += f"From: {email.sender}\nSubject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"
    trip = llm.extract(
        f"Today is {today}. The hiking trip I need is the one on the coming Saturday. Emails:\n\n{text}",
        HikingTrip,
        instructions="Find the hiking trip on the coming Saturday (relative to today's date) in these emails. Set found to true only if such a trip is mentioned. Give its location, and its start time in the format HH:MM (24-hour clock).",
    )
    if trip.found:
        print(f"Location: {trip.location}")
        print(f"Time: {trip.time}")
    else:
        print("I found no hiking trip on Saturday in your received emails.")

find_hiking_trip()
```