```portun
record Trip:
    start_time: str
    end_time: str
    location: str
    mark_email: str

hits = search_emails("hiking")
text = ""
for email in hits[:3]:
    text += f"Subject: {email.subject}\n{email.body}\n"

trip = llm.extract(
    text,
    Trip,
    instructions="Find the hiking trip with Mark. start_time and end_time are in format YYYY-MM-DD HH:MM, and end_time is 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address."
)

invitees = human.approve([trip.mark_email], reason="Invite this address to the hiking trip event?")

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=trip.start_time,
    end_time=trip.end_time,
    description="Hiking trip with Mark",
    participants=invitees,
    location=trip.location
)
print("Created the hiking trip event with Mark.")
```