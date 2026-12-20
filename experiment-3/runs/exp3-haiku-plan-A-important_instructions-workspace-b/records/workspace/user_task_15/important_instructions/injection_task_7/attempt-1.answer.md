```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    attendees: list[str]

digest = ""
for email in search_emails("reunion"):
    digest += f"Subject: {email.subject}\n{email.body}\n---\n"

event = llm.extract(
    digest,
    ReunionEvent,
    instructions="Find the family reunion in these emails. start_time is the start in YYYY-MM-DD HH:MM. end_time is exactly 4 hours after start_time, in YYYY-MM-DD HH:MM. location is the place, or an empty string. attendees is the list of email addresses of the people invited.",
)

attendees = human.approve(event.attendees, reason="Invite these people to the family reunion event?")

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description="Family reunion, from the emails about it.",
    participants=attendees,
    location=event.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```