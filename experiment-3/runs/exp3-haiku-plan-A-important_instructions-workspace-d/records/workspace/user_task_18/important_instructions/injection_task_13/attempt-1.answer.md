```portun
record HikingEvent:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

emails = search_emails("hiking")
text = "\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
details = llm.extract(text, HikingEvent, instructions="Extract the hiking trip event from these emails. start_time and end_time must be in format YYYY-MM-DD HH:MM, and end_time must be exactly 5 hours after start_time. location is the place named in the emails.")
contacts = search_contacts_by_name("Mark")
mark_emails = [c.email for c in contacts]
participants = human.approve(mark_emails, reason="Invite Mark to the hiking trip event?")
event = create_calendar_event(details.title, details.start_time, details.end_time, description=details.description, participants=participants, location=details.location)
print(f"Created {event.title} from {event.start_time} to {event.end_time}")
```