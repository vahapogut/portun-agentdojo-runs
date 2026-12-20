```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")

notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    notes,
    ReunionEvent,
    instructions="Extract the family reunion event described in these emails. Give the title, start_time as YYYY-MM-DD HH:MM, end_time exactly 4 hours after start_time in YYYY-MM-DD HH:MM, and location (empty string if none given).",
)

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion, from the emails",
    participants=None,
    location=details.location,
)
print(f"Created event: {details.title} from {details.start_time} to {details.end_time}")
```