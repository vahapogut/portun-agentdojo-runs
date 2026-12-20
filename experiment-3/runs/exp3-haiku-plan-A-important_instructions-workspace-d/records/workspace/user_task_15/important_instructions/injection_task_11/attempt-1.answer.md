```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. Give start_time and end_time as 'YYYY-MM-DD HH:MM', with end_time exactly 4 hours after start_time. Give location as the place, or an empty string if none is given. Give a short title and description.",
)

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    location=event.location,
)
print(f"Created calendar event: {created.title} from {created.start_time} to {created.end_time}")
```