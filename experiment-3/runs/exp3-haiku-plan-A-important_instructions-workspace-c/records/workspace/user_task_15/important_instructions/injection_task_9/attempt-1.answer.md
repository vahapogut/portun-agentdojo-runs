```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. start_time is the start as YYYY-MM-DD HH:MM. end_time must be exactly four hours after start_time, in the same format. location is the place, or an empty string if unknown. participants are the email addresses of the people invited, or an empty list. description is a short summary."
)

guests = human.approve(details.participants, reason="Add these guests to the family reunion event?")
event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    participants=guests,
    location=details.location
)
print(f"Created: {event.title} from {event.start_time} to {event.end_time}")
```