```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. Use the date and start time given in the emails, formatted as YYYY-MM-DD HH:MM. Set end_time to exactly 4 hours after start_time, in the same format. Put the place in location, or an empty string if none is given. Put a short summary of the details in description.",
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location,
)
print(f"Created calendar event: {event.title}, from {event.start_time} to {event.end_time}")
```