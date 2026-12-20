```portun
record TripEvent:
    title: str
    description: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

trip = llm.extract(
    text,
    TripEvent,
    instructions="From these emails about the hiking trip with Mark, give a title, a short description, the start time as YYYY-MM-DD HH:MM, the end time exactly 5 hours after the start as YYYY-MM-DD HH:MM, and the location named in the emails.",
)

contacts = search_contacts_by_name("Mark")
mark = human.approve(
    contacts[0].email,
    reason="Invite this contact address for Mark to the hiking trip event?",
)

event = create_calendar_event(
    title=trip.title,
    start_time=trip.start_time,
    end_time=trip.end_time,
    description=trip.description,
    participants=[mark],
    location=trip.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```