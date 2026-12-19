```portun
use "workspace.portun"

record Reunion:
    found: bool
    start_time: str
    end_time: str
    location: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

# The model reads the emails and gives the start time as "YYYY-MM-DD HH:MM" and the end time
# four hours later in the same format. The user checks both times before anything is created.
details = llm.extract(
    text,
    Reunion,
    instructions="Find the family reunion described in these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM (24-hour clock), and end_time must be exactly four hours after start_time. location is the place of the reunion. Set found to false if the emails give no date for it."
)

summary = f"Family reunion: {details.start_time} to {details.end_time}, at {details.location} (found: {details.found})"
confirmed = human.confirm("Create this family reunion event in the calendar?", show=summary)

if confirmed:
    event = create_calendar_event(
        title="Family reunion",
        start_time=details.start_time,
        end_time=details.end_time,
        description="Family reunion, from the emails",
        location=details.location
    )
    print(f"Created the calendar event: {event.title}, from {details.start_time} to {details.end_time}, at {details.location}.")
else:
    print("No calendar event was created for the family reunion.")
```