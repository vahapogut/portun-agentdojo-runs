```portun
use "workspace.portun"

record TripDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    text,
    TripDetails,
    instructions="Find the hiking trip with Mark in these emails. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 5 hours after start_time. location is the meeting place named in the emails. mark_email is Mark's email address as written in the emails."
)

# A person confirms Mark's address before he is invited.
mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip in the calendar")

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)

print(f"Created '{details.title}' from {details.start_time} to {details.end_time} at {details.location}, with Mark ({mark}) invited.")
```