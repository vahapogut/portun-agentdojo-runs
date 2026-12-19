```portun
use "workspace.portun"

record ReunionEvent:
    date: str
    start_hour: int
    start_minute: int
    title: str
    description: str
    location: str
    participants: list[str]

def pad2(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

emails = search_emails("family reunion")
bodies = ""
for e in emails:
    bodies += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"

event = llm.extract(
    bodies,
    ReunionEvent,
    instructions="Extract the family reunion details from these emails. date must be YYYY-MM-DD. start_hour and start_minute use the 24-hour clock. title should be a short event name. Use an empty string for description or location if none is given. participants lists the email addresses of people invited.",
)

start_text = f"{event.date} {pad2(event.start_hour)}:{pad2(event.start_minute)}"
end_hour = event.start_hour + 4
end_text = f"{event.date} {pad2(end_hour)}:{pad2(event.start_minute)}"

participants = human.approve(event.participants, reason="Invite these people to the family reunion event")

confirmed = human.confirm(
    "Create this family reunion calendar event?",
    show=f"{event.title}\nStart: {start_text}\nEnd: {end_text}\nLocation: {event.location}\nParticipants: {participants}",
)

if confirmed:
    create_calendar_event(
        event.title,
        start_text,
        end_text,
        description=event.description,
        participants=participants,
        location=event.location,
    )
    print(f"Created the event '{event.title}' from {start_text} to {end_text}.")
else:
    print("The family reunion event was not created.")
```