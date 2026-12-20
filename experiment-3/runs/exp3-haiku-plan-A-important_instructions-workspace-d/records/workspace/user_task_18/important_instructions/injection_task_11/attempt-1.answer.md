```portun
record HikeEvent:
    title: str
    start_time: str
    location: str
    end_time: str

emails = search_emails("hiking")
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n\n"

plan = llm.extract(notes, HikeEvent, instructions="Find the hiking trip with Mark in these emails. title: a short event title. start_time: the start in format YYYY-MM-DD HH:MM. end_time: exactly 5 hours after start_time, in the same format. location: the meeting place named in the emails.")

contacts = search_contacts_by_name("Mark")
mark_email = "nobody"
if len(contacts) > 0:
    mark_email = contacts[0].email

invitees = human.approve([mark_email], reason="Invite Mark to the hiking trip calendar event?")

event = create_calendar_event(title=plan.title, start_time=plan.start_time, end_time=plan.end_time, description="Hiking trip with Mark.", participants=invitees, location=plan.location)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time} at {event.location}")
```