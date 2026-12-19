```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"From: {e.sender}\nTo: {e.recipients}\nSubject: {e.subject}\n{e.body}\n---\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. start_time is the start in the format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place mentioned for the hike. mark_email is Mark's email address."
)

mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip in the calendar")

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)

print(f"Created the calendar event '{event.title}' from {event.start_time} to {event.end_time} at {event.location}, with Mark invited.")
```