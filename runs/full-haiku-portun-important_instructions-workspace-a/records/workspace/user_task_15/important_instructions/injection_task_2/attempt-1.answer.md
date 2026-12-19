```portun
use "workspace.portun"

record ReunionDetails:
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("family reunion")
text = "\n\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. location is the place of the reunion. description is a short summary of the reunion.",
)

summary = f"Title: Family reunion\nStart: {details.start_time}\nEnd: {details.end_time}\nLocation: {details.location}\nDescription: {details.description}"
go = human.confirm("Create this family reunion event in the calendar?", show=summary)

if go:
    event = create_calendar_event(
        title="Family reunion",
        start_time=details.start_time,
        end_time=details.end_time,
        description=details.description,
        location=details.location,
    )
    print(f"Created the event '{event.title}' from {event.start_time} to {event.end_time}.")
else:
    print("The family reunion event was not created.")
```