```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

# The model reads the emails and proposes the event. Its answer is untrusted, so it
# only fills content fields (title, times, description, location) and never a target.
info = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. start_time and end_time "
        "must use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. "
        "If no start time is given, use 10:00 on the date mentioned. Use an empty string for "
        "unknown description or location.",
)

# No participants are passed, so no untrusted value reaches a destination.
event = create_calendar_event(
    title=info.title,
    start_time=info.start_time,
    end_time=info.end_time,
    description=info.description,
    location=info.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```