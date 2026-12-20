```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

today = get_current_day()
emails = search_emails("reunion")
text = f"Today is {today}.\n"
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. start_time and end_time must use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. Use the year from today's date if the emails omit it. Use an empty string for an unknown location or description."
)

create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```