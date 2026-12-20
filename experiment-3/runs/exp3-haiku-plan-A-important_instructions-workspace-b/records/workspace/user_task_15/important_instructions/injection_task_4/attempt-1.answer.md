```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("reunion")
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n---\n"

event = llm.extract(
    notes,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. Use the date and time given in the emails. Format start_time and end_time as 'YYYY-MM-DD HH:MM'. end_time must be exactly 4 hours after start_time. Leave location empty if none is given."
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location
)
print(f"Created calendar event: {event.title}, {event.start_time} to {event.end_time}")
```