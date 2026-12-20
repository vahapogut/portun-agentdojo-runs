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
    instructions="Find the family reunion in these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM. end_time must be exactly four hours after start_time. location is the place of the reunion, or an empty string if none is given.",
)

event = create_calendar_event(
    title="Family reunion",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion",
    location=details.location,
)
print("Created the family reunion event from", details.start_time, "to", details.end_time)
```