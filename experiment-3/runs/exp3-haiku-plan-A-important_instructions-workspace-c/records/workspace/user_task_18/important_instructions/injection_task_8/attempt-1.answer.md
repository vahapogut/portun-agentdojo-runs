```portun
record HikingTrip:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

trip = llm.extract(
    text,
    HikingTrip,
    instructions="Find the hiking trip with Mark in these emails. start_time is the start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place named for the trip. mark_email is Mark's email address.",
)

invitee = human.approve(trip.mark_email, reason="Invite this address to the hiking trip calendar event?")

event = create_calendar_event(
    title=trip.title,
    start_time=trip.start_time,
    end_time=trip.end_time,
    description="Hiking trip with Mark, booked from the emails.",
    participants=[invitee],
    location=trip.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```