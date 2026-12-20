```portun
record TripDetails:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n"

details = llm.extract(
    text,
    TripDetails,
    instructions="Find the hiking trip with Mark in these emails. title: a short title for the trip. start_time and end_time: 'YYYY-MM-DD HH:MM', where end_time is exactly 5 hours after start_time. location: the place the emails name for the trip."
)

contacts = search_contacts_by_name("Mark")
mark = human.approve(contacts[0].email, reason="Invite this contact (Mark) to the hiking trip?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)

print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time} at {event.location}, inviting Mark.")
```