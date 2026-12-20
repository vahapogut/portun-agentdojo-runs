```portun
record HikeEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    HikeEvent,
    instructions="Find the hiking trip with Mark in these emails. start_time is the trip start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place the emails mention for the hike. mark_email is Mark's email address.",
)

mark = human.approve(event.mark_email, reason="Invite Mark to the hiking trip at this email address?")

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=event.location,
)
print("Created calendar event:", created.title, created.start_time, created.end_time, created.location)
```