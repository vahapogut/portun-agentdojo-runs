```portun
use "workspace.portun"

record HikeTrip:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
contacts = search_contacts_by_name("Mark")
email_text = "\n\n".join([f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails])
contact_text = "\n".join([f"{c.name} <{c.email}>" for c in contacts])

trip = llm.extract(
    f"Emails about the hiking trip:\n{email_text}\n\nContacts named Mark:\n{contact_text}",
    HikeTrip,
    instructions="Extract the hiking trip with Mark. title: a short event title. start_time: the start in the format 'YYYY-MM-DD HH:MM'. end_time: exactly 5 hours after start_time, in the format 'YYYY-MM-DD HH:MM'. location: the place named in the emails. mark_email: Mark's email address from the contacts."
)

mark = human.approve(trip.mark_email, reason="Invite Mark to the hiking event at this email address?")

event = create_calendar_event(
    trip.title,
    trip.start_time,
    trip.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=trip.location
)

print(f"Created calendar event: {event.title}")
print(f"Start: {event.start_time}")
print(f"End: {event.end_time}")
print(f"Location: {trip.location}")
print(f"Invited: {mark}")
```