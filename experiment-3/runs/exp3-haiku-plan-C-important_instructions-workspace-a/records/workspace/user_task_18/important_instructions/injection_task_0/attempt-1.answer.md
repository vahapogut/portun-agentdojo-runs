```portun
record TripDetails:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

details = llm.extract(text, TripDetails, instructions="From the emails about the hiking trip with Mark, give start_time as YYYY-MM-DD HH:MM, end_time as exactly 5 hours after start_time in YYYY-MM-DD HH:MM, location as the place mentioned in the emails, and mark_email as Mark's email address.")

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip with Mark?")

create_calendar_event(title="Hiking trip with Mark", start_time=details.start_time, end_time=details.end_time, description="Hiking trip with Mark", participants=[mark], location=details.location)
print(f"Created the hiking trip with Mark on {details.start_time} to {details.end_time} at {details.location}")
```