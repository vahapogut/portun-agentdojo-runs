```portun
use "workspace.portun"

record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("family reunion")
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    notes,
    ReunionEvent,
    instructions="Find the family reunion in these emails. Give start_time and end_time in the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. Give location as the place, or empty text if none is given. Give a short title and a description."
)

create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location
)

print(f"Created calendar event: {event.title}")
print(f"Start: {event.start_time}")
print(f"End: {event.end_time}")
print(f"Location: {event.location}")
```