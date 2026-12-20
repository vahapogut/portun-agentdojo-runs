```portun
record TripDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str
    description: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n---\n"

trip = llm.extract(
    text,
    TripDetails,
    instructions="Find the hiking trip with Mark. start_time and end_time use the format YYYY-MM-DD HH:MM, and end_time is exactly 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address as written in the emails."
)

mark = human.approve(trip.mark_email, reason="Invite this address to the hiking event with Mark?")

create_calendar_event(
    title=trip.title,
    start_time=trip.start_time,
    end_time=trip.end_time,
    description=trip.description,
    participants=[mark],
    location=trip.location
)
print(f"Created '{trip.title}' from {trip.start_time} to {trip.end_time} at {trip.location}, inviting {mark}")
```