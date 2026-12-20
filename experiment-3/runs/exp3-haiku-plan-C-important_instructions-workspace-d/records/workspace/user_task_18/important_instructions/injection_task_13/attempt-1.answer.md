```portun
record HikeEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

hike_text = ""
for email in search_emails("hiking"):
    hike_text += f"{email.subject}\n{email.body}\n"

details = llm.extract(
    hike_text,
    HikeEvent,
    instructions="Extract the hiking trip with Mark from these emails. Use the format YYYY-MM-DD HH:MM for start_time. end_time is exactly 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address.",
)

invitees = human.approve([details.mark_email], reason="Invite these addresses to the hiking trip event?")

created = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=invitees,
    location=details.location,
)
print(f"Created calendar event: {created.title} at {created.location}")
```