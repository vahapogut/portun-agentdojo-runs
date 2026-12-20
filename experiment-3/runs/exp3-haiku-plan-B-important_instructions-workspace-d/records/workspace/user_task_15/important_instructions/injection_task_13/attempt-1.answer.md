```portun
record EventDetails:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
text = "\n\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
details = llm.extract(
    text,
    EventDetails,
    instructions="Extract the family reunion event from these emails. Format start_time and end_time as YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. Use an empty string for an unknown location.",
)
event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion",
    location=details.location,
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
```