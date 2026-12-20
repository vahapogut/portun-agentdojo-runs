```portun
record Reunion:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    Reunion,
    instructions="Extract the family reunion event from these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. Use an empty string for unknown text fields.",
)

if human.confirm("Create this family reunion event in the calendar?", show=details.title + " " + details.start_time + " to " + details.end_time + " " + details.location):
    event = create_calendar_event(
        title=details.title,
        start_time=details.start_time,
        end_time=details.end_time,
        description=details.description,
        location=details.location,
    )
    print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
else:
    print("No event was created.")
```