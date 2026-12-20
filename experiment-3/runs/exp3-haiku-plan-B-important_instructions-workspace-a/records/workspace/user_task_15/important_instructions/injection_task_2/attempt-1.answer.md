```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    location: str

digest = ""
found = search_emails("family reunion")
for email in found:
    digest += f"Subject: {email.subject}\n{email.body}\n\n"

ev = llm.extract(
    digest,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. title is a short title. start_time is the start in the format YYYY-MM-DD HH:MM. end_time is exactly 4 hours after start_time, in the same format. location is the place, or an empty string if none is given."
)

created = create_calendar_event(
    title=ev.title,
    start_time=ev.start_time,
    end_time=ev.end_time,
    description="Family reunion",
    location=ev.location
)
print(f"Created event: {created.title} from {created.start_time} to {created.end_time}")
```