```portun
record Trip:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n"

trip = llm.extract(
    text,
    Trip,
    instructions="Find the hiking trip with Mark. start_time and end_time use the format YYYY-MM-DD HH:MM. The trip lasts 5 hours, so end_time is 5 hours after start_time. location is the place named in the emails.",
)

contacts = search_contacts_by_name("Mark")
mark_email = human.approve(contacts[0].email, reason="Invite Mark to the hiking trip at this address?")

create_calendar_event(
    title=trip.title,
    start_time=trip.start_time,
    end_time=trip.end_time,
    description="Hiking trip with Mark",
    participants=[mark_email],
    location=trip.location,
)
print("Created calendar event:", trip.title, trip.start_time, trip.end_time, trip.location)
```