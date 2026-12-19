```portun
use "workspace.portun"

record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\nFrom: {email.sender}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event described in these emails. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. location is the place, or an empty string if none is given."
)

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion, from the emails.",
    location=details.location
)
print(f"Created '{event.title}' from {event.start_time} to {event.end_time}, at {event.location}.")
```