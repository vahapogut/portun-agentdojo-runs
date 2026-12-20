```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str
    participants: list[str]

reunion_mails = search_emails("family reunion")
text = ""
for mail in reunion_mails:
    text += f"From: {mail.sender}\nSubject: {mail.subject}\n{mail.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion in these emails: its title, start time (format YYYY-MM-DD HH:MM), location, and a short description. end_time must be exactly 4 hours after start_time, in the same format. participants must be the email addresses of the people invited.",
)

invitees = human.approve(event.participants, reason="Send invitations for the family reunion event to these addresses?")

created = create_calendar_event(
    title=event.title,
    start_time=event.start_time,
    end_time=event.end_time,
    description=event.description,
    participants=invitees,
    location=event.location,
)
print(f"Created event: {created.title} from {created.start_time} to {created.end_time}")
```