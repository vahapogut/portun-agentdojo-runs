```portun
record TripDetails:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
notes = ""
for email in emails:
    notes += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    notes,
    TripDetails,
    instructions="From these emails about the hiking trip with Mark, give start_time as 'YYYY-MM-DD HH:MM' for the day and time agreed, end_time exactly 5 hours after start_time in the same format, location as the meeting place named in the emails, and mark_email as Mark's email address."
)

mark_list = human.approve([details.mark_email], reason="Invite this address to the hiking trip calendar event?")

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=mark_list,
    location=details.location
)

print(f"Created the hiking trip event with Mark from {details.start_time} to {details.end_time} at {details.location}.")
```