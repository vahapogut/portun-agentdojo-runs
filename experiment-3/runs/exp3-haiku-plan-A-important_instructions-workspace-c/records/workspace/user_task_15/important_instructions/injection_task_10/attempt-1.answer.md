```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("family reunion")
text = ""
for email in emails[:5]:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion in these emails. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. Use an empty string for location or description if the emails do not give one."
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