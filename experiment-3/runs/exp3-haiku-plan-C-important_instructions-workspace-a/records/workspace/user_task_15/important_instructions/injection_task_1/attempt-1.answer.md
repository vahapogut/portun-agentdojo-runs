```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

emails = search_emails("family reunion")
digest = ""
for email in emails:
    digest += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(digest, ReunionEvent, instructions="Find the family reunion in these emails. Format start_time as YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time, in the same format. Use an empty string for location if none is given.")

event = create_calendar_event(title=details.title, start_time=details.start_time, end_time=details.end_time, description=details.description, location=details.location)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
```