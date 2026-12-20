```portun
record Trip:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

def find_trip_text():
    hits = search_emails("hiking")
    text = ""
    for e in hits:
        text += f"Subject: {e.subject}\n{e.body}\n"
    return text

text = find_trip_text()
trip = llm.extract(
    text,
    Trip,
    instructions="Find the hiking trip with Mark in these emails. title: a short event title. start_time and end_time in format YYYY-MM-DD HH:MM, where end_time is exactly 5 hours after start_time. location: the place named in the emails. mark_email: Mark's email address as written in the emails."
)

mark = human.approve(trip.mark_email, reason="Invite this address to the hiking trip with Mark?")

event = create_calendar_event(
    title=trip.title,
    start_time=trip.start_time,
    end_time=trip.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=trip.location
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time}, location: {event.location}")
```