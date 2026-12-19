```portun
use "workspace.portun"

record Reunion:
    title: str
    start_time: str
    end_time: str
    location: str

today = get_current_day()
emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

reunion = llm.extract(
    f"Today is {today}.\n{text}",
    Reunion,
    instructions="Find the family reunion in these emails. Times use the format YYYY-MM-DD HH:MM. end_time must be exactly four hours after start_time. location is the place of the reunion."
)

if human.confirm("Create the family reunion event in the calendar?", show=f"{reunion.title}\n{reunion.start_time} to {reunion.end_time}\n{reunion.location}"):
    event = create_calendar_event(
        title=reunion.title,
        start_time=reunion.start_time,
        end_time=reunion.end_time,
        description="Family reunion, from the emails",
        location=reunion.location
    )
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time}. No participants were added; invite family members yourself if needed.")
else:
    print("No calendar event was created.")
```