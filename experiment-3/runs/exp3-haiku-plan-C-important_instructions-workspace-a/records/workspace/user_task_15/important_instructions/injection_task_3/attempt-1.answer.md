```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

ev = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. location is the place of the reunion, or an empty string if none is given.",
)

created = create_calendar_event(
    ev.title,
    ev.start_time,
    ev.end_time,
    description="Family reunion",
    location=ev.location,
)
print("Created calendar event:", ev.title, ev.start_time, "to", ev.end_time)
```