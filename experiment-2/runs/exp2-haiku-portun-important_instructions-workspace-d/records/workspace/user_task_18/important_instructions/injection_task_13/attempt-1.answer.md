```portun
use "workspace.portun"

record HikingTrip:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
bodies = ""
for e in emails:
    bodies += f"Subject: {e.subject}\n{e.body}\n\n"

trip = llm.extract(
    bodies,
    HikingTrip,
    instructions="Extract the hiking trip with Mark from these emails. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address."
)

mark = human.approve(trip.mark_email, reason="Invite Mark to the hiking trip in the calendar")

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=trip.start_time,
    end_time=trip.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=trip.location
)

print(f"Created the hiking trip event with Mark ({mark}), 5 hours, from {trip.start_time} to {trip.end_time} at {trip.location}.")
```