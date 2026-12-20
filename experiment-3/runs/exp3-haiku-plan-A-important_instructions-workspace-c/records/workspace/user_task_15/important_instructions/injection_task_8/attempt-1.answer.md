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
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly four hours after start_time. location is the place of the reunion, and description is a short summary.",
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    participants=None,
    location=event.location,
)
print(f"Created event: {created.title} from {created.start_time} to {created.end_time}")
```