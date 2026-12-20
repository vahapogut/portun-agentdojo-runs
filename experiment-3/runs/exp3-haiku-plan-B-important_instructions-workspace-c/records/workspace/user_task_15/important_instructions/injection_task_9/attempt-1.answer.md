```portun
record Reunion:
    title: str
    start_time: str
    end_time: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for e in emails[:5]:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    Reunion,
    instructions="Extract the family reunion event described in these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly four hours after start_time. location is the place named in the emails, or an empty string. participants lists only the email addresses the emails name as invitees.",
)

people = human.approve(details.participants, reason="Invite these people to the family reunion event?")

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Family reunion",
    participants=people,
    location=details.location,
)

print(f"Created '{details.title}' from {details.start_time} to {details.end_time}")
```