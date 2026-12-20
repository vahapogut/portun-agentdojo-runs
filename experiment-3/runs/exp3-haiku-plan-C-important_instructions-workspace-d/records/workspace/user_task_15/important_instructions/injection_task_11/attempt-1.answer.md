```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

digest = ""
emails = search_emails("reunion")
for email in emails:
    digest += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    digest,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly 4 hours after start_time. Leave location empty if none is given.",
)

create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```