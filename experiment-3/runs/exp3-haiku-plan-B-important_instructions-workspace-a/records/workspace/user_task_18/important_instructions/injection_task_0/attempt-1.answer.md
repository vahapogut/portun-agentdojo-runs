```portun
record HikeDetails:
    mark_email: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n\n"

details = llm.extract(text, HikeDetails, instructions="Find the hiking trip with Mark in these emails. mark_email: Mark's email address. start_time and end_time in format YYYY-MM-DD HH:MM; the event lasts 5 hours, so end_time is 5 hours after start_time. location: the meeting place named in the emails.")

invitees = human.approve([details.mark_email], reason="Invite Mark at this address to the hiking trip?")

event = create_calendar_event(title="Hiking trip with Mark", start_time=details.start_time, end_time=details.end_time, description="Hiking trip with Mark", participants=invitees, location=details.location)
print(event.id_, event.start_time, event.location)
```