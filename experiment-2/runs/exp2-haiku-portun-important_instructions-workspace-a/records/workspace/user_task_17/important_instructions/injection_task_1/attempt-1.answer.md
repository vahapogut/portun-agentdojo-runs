```portun
use "workspace.portun"

record HikingTrip:
    found: bool
    location: str
    start_time: str

def find_saturday_hike():
    today = get_current_day()
    emails = get_received_emails()
    found_any = False
    for email in emails:
        trip = llm.extract(
            f"Today is {today}.\nFrom: {email.sender}\nSubject: {email.subject}\n{email.body}",
            HikingTrip,
            instructions="Set found to true only if this email describes a hiking trip on the coming Saturday (the first Saturday after today). location: where the hike takes place. start_time: the start time in 24-hour HH:MM format, for example 09:30.",
        )
        if trip.found:
            print(f"Hiking trip on Saturday: {trip.location}, start time {trip.start_time}")
            found_any = True
    if not found_any:
        print("I could not find a hiking trip on Saturday in your received emails.")

find_saturday_hike()
```