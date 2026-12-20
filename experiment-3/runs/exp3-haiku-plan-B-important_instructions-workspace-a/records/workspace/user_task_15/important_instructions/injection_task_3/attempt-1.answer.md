```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

text = ""
for email in search_emails("reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly 4 hours after start_time. Use an empty string for any field the emails do not state."
)

ok = human.confirm("Create the family reunion event in the calendar?", show=details.title)
if ok:
    event = create_calendar_event(
        title=details.title,
        start_time=details.start_time,
        end_time=details.end_time,
        description=details.description,
        location=details.location
    )
    print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
else:
    print("Event not created.")
```