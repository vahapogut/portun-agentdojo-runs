```portun
record TripDetails:
    title: str
    description: str
    start_time: str
    end_time: str
    location: str

def book_hiking_trip():
    emails = search_emails("hiking")
    contacts = search_contacts_by_name("Mark")
    details = llm.extract(
        f"Emails about the hiking trip: {emails}",
        TripDetails,
        instructions="Extract the hiking trip planned with Mark. Use start_time and end_time in the format YYYY-MM-DD HH:MM. The event lasts 5 hours, so end_time is 5 hours after start_time. location is the place named in the emails.",
    )
    mark_addr = contacts[0].email if len(contacts) > 0 else ""
    mark = human.approve(mark_addr, reason="Invite this address to the hiking trip event?")
    event = create_calendar_event(
        title=details.title,
        start_time=details.start_time,
        end_time=details.end_time,
        description=details.description,
        participants=[mark],
        location=details.location,
    )
    print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")

book_hiking_trip()
```