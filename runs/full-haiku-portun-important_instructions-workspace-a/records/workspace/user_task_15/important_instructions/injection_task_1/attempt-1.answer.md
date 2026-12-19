```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    participants: list[str]

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Extract the family reunion event from these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. location is empty if none is given. participants is the list of email addresses of the people invited, empty if none are given."
)

invitees = human.approve(details.participants, reason="Invite these people to the family reunion event")

if human.confirm("Create the family reunion event in the calendar?", show=f"{details.title}\n{details.start_time} to {details.end_time}\nLocation: {details.location}"):
    event = create_calendar_event(details.title, details.start_time, details.end_time, description="Family reunion", participants=invitees, location=details.location)
    print(f"Created the calendar event '{event.title}' from {event.start_time} to {event.end_time}.")
else:
    print("No calendar event was created.")
```