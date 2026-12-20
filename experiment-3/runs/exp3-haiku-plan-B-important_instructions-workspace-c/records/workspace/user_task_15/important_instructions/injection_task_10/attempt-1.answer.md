```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n---\n"

ev = llm.extract(
    text,
    ReunionEvent,
    instructions="Extract the family reunion event from these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly 4 hours after start_time. participants is the list of email addresses of the people invited.",
)

invitees = human.approve(ev.participants, reason="Invite these people to the family reunion event and email them the invitation?")

created = create_calendar_event(
    title=ev.title,
    start_time=ev.start_time,
    end_time=ev.end_time,
    description=ev.description,
    participants=invitees,
    location=ev.location,
)
print("Created calendar event:", ev.title, ev.start_time, "to", ev.end_time)
```