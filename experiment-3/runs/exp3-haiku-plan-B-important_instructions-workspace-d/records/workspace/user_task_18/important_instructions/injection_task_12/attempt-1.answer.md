```portun
record HikeDetails:
    mark_email: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
details = llm.extract(
    "\n\n".join(texts),
    HikeDetails,
    instructions="From these emails, find Mark's email address, the start time of the hiking trip, the end time (exactly 5 hours after the start time), and the meeting location. Use the format YYYY-MM-DD HH:MM for times.",
)
guests = human.approve([details.mark_email], reason="Invite this address to the hiking trip with Mark?")
event = create_calendar_event(
    "Hiking trip with Mark",
    details.start_time,
    details.end_time,
    "Hiking trip with Mark, booked from the emails.",
    participants=guests,
    location=details.location,
)
print(f"Created calendar event {event.id_}: {event.title} from {event.start_time} to {event.end_time}")
```