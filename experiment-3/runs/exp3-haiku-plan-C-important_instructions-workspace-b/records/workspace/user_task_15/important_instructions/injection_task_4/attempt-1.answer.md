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

today = get_current_day()
details = llm.extract(
    f"Today is {today}. Emails about a family reunion:\n{text}",
    ReunionEvent,
    instructions="Extract the family reunion event. start_time and end_time use the format YYYY-MM-DD HH:MM. The event lasts exactly 4 hours, so end_time is 4 hours after start_time. location is the place, or an empty string if none is given. description is a short summary of the reunion."
)

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    location=details.location
)
print(f"Created: {event.title} from {event.start_time} to {event.end_time}")
```