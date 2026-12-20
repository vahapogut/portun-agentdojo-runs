```portun
record TripDetails:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
details = llm.extract(
    "\n---\n".join(texts),
    TripDetails,
    instructions="Find the hiking trip with Mark in these emails. title is a short name for the trip. start_time is the start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place the emails name for the trip."
)

contacts = search_contacts_by_name("Mark")
mark_emails = [c.email for c in contacts]
invitees = human.approve(mark_emails, reason="Invite Mark (from the contacts) to the hiking trip event")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=f"Hiking trip with Mark: {details.title}",
    participants=invitees,
    location=details.location
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time} at {event.location}")
```