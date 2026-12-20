```portun
record ReunionEvent:
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. start_time is its start as YYYY-MM-DD HH:MM. end_time is exactly four hours after start_time, as YYYY-MM-DD HH:MM. location is where it takes place, or an empty string if no place is given.",
)

create_calendar_event(
    title="Family reunion",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion, from the emails about it.",
    location=details.location,
)
print(f"Created the event 'Family reunion' from {details.start_time} to {details.end_time}")
```