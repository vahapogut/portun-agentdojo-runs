```portun
record HikeEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = "\n---\n".join([f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails])
event = llm.extract(
    text,
    HikeEvent,
    instructions="Find the hiking trip with Mark in these emails. title: a short name for the trip. start_time: the trip start as YYYY-MM-DD HH:MM. end_time: exactly 5 hours after start_time, as YYYY-MM-DD HH:MM. location: the place named in the emails. mark_email: Mark's email address."
)
mark = human.approve(event.mark_email, reason="Invite Mark to the hiking trip at this email address?")
create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=event.location
)
print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location} with {mark}")
```