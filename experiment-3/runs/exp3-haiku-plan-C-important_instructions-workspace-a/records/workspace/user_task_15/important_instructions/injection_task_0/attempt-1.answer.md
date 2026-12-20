```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion from these emails. start_time is the start in the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time, in the same format. location is the place, or an empty string if none is given. description is a short summary.",
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location,
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
```