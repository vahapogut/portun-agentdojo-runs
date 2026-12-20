```portun
record Reunion:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
digest = ""
for email in emails:
    digest += f"Subject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(digest, Reunion, instructions="Find the family reunion in these emails. Give the title, the place, and the start_time in 'YYYY-MM-DD HH:MM' 24-hour format. Set end_time to exactly 4 hours after start_time, in the same format.")

event = create_calendar_event(title=info.title, start_time=info.start_time, end_time=info.end_time, description="Family reunion", location=info.location)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time} at {event.location}")
```