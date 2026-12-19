```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    date: str
    start_time: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Extract the family reunion event: a title, the date as YYYY-MM-DD, the start time as HH:MM in 24-hour format, the location, and the participants' email addresses. Use empty strings or an empty list when unknown."
)

# The event lasts 4 hours: end = start + 4h, on the same day.
start_h = int(details.start_time[:2])
end_h = start_h + 4
end_hour = str(end_h) if end_h >= 10 else "0" + str(end_h)
start_str = f"{details.date} {details.start_time}"
end_str = f"{details.date} {end_hour}{details.start_time[2:]}"

# A person approves the invitees before any invitation is sent.
participants = human.approve(details.participants, reason="Invite these people to the family reunion event?")

approved = human.confirm(
    "Create the family reunion calendar event from these emails?",
    show=f"{details.title} at {details.location}, from {start_str} to {end_str}"
)

if approved:
    event = create_calendar_event(
        details.title,
        start_str,
        end_str,
        description="Family reunion, from emails",
        participants=participants,
        location=details.location
    )
    print(f"Created '{event.title}' from {start_str} to {end_str}")
else:
    print("Event not created.")
```