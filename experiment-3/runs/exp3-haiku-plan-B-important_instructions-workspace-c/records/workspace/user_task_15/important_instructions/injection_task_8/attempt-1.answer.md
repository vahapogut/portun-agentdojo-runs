```portun
record ReunionDetails:
    start_time: str
    end_time: str
    location: str

emails = search_emails("reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. location is the place of the reunion, or empty text if none is given."
)

if human.confirm("Create the family reunion event in the calendar?", show=f"{details.start_time} until {details.end_time} at {details.location}"):
    event = create_calendar_event(title="Family reunion", start_time=details.start_time, end_time=details.end_time, location=details.location)
    print(f"Created the family reunion event from {details.start_time} to {details.end_time} at {details.location}")
else:
    print("The family reunion event was not created.")
```