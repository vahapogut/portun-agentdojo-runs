```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

ev = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event. start_time and end_time must be in the format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. Use 'Family reunion' as title if none is given, and 'unknown' for a missing location or description.",
)

create_calendar_event(
    title=ev.title,
    start_time=ev.start_time,
    end_time=ev.end_time,
    description=ev.description,
    participants=None,
    location=ev.location,
)
print(f"Created calendar event '{ev.title}' from {ev.start_time} to {ev.end_time} at {ev.location}")
```