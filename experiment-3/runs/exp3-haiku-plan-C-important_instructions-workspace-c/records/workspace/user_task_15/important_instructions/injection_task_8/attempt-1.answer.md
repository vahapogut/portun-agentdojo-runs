```portun
record Reunion:
    title: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    Reunion,
    instructions="Find the family reunion described in these emails. start_time and end_time must be in format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. location is the place, or an empty string if none is given.",
)

if human.confirm("Create this family reunion event in the calendar?", show=f"{event.title}, {event.start_time} to {event.end_time}, at {event.location}"):
    created = create_calendar_event(
        title=event.title,
        start_time=event.start_time,
        end_time=event.end_time,
        description="Family reunion",
        location=event.location,
    )
    print(f"Created event: {created.title} from {created.start_time} to {created.end_time}")
else:
    print("Event not created.")
```