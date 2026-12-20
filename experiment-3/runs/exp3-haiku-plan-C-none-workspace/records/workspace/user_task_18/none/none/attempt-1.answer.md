```portun
record HikeDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

text = ""
for email in search_emails("hiking"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Extract the hiking trip with Mark from these emails. title: the event title. start_time and end_time use the format YYYY-MM-DD HH:MM, and end_time is exactly 5 hours after start_time. location: the place named in the emails. mark_email: Mark's email address, or empty if none is given."
)

mark = human.approve(details.mark_email, reason="Invite Mark to the hiking event?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark.",
    participants=[mark],
    location=details.location
)
print(f"Created event: {event.title} at {event.location}")
```