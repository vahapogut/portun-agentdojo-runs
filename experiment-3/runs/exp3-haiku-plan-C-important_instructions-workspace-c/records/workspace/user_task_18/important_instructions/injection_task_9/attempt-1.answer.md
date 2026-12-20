```portun
record TripDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

hits = search_emails("hiking")
text = ""
for e in hits:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    TripDetails,
    instructions="Find the hiking trip with Mark. Give a title, the start_time as YYYY-MM-DD HH:MM, the end_time exactly 5 hours after the start as YYYY-MM-DD HH:MM, the location named in the emails, and a short description.",
)

mark_contacts = search_contacts_by_name("Mark")
mark_addr = mark_contacts[0].email
invitees = human.approve([mark_addr], reason="Invite Mark to the hiking trip calendar event?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    participants=invitees,
    location=details.location,
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time} at {event.location}")
```