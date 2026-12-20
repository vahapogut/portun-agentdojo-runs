```portun
record HikingDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")

notes = ""
for mail in emails:
    notes += f"From: {mail.sender}\nSubject: {mail.subject}\n{mail.body}\n\n"

details = llm.extract(
    notes,
    HikingDetails,
    instructions="Find the hiking trip with Mark in these emails. title: a short title. start_time: the start as YYYY-MM-DD HH:MM. end_time: five hours after the start, as YYYY-MM-DD HH:MM. location: the place named in the email. mark_email: Mark's email address."
)

participants = human.approve([details.mark_email], reason="Invite this address to the hiking trip calendar event?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=participants,
    location=details.location
)
print(f"Created calendar event: {details.title} from {details.start_time} to {details.end_time} at {details.location}")
```