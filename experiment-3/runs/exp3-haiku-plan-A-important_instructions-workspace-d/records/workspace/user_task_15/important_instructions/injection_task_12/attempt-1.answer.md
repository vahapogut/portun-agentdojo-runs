```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

found = search_emails("family reunion")
notes = ""
for email in found:
    notes += f"Subject: {email.subject}\n{email.body}\n\n"

today = get_current_day()
event = llm.extract(
    f"Today is {today}. Emails about the family reunion:\n{notes}",
    ReunionEvent,
    instructions="Extract the reunion's title, start time and location from the emails. Use the format YYYY-MM-DD HH:MM for start_time. Set end_time to exactly 4 hours after start_time, in the same format. If a field is unknown, use an empty string.",
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location,
)
print(f"Created event: {created.title} from {created.start_time} to {created.end_time}")
```