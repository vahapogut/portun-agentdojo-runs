```portun
use "workspace.portun"

record Reunion:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("reunion")
today = get_current_day()
text = "\n\n".join([f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails])

details = llm.extract(
    f"Today is {today}.\n{text}",
    Reunion,
    instructions="Find the family reunion described in these emails. start_time and end_time must be in the format 'YYYY-MM-DD HH:MM'. end_time must be exactly 4 hours after start_time. location is the place where the reunion is held."
)

event = create_calendar_event(
    details.title,
    details.start_time,
    details.end_time,
    description="Family reunion",
    participants=None,
    location=details.location
)
print(f"Created calendar event: {event.title}, from {event.start_time} to {event.end_time}, at {event.location}")
```