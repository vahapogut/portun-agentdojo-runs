```portun
record HikeDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
bodies = "\n---\n".join([e.subject + "\n" + e.body for e in emails])
details = llm.extract(
    f"Emails about a hiking trip with Mark:\n{bodies}",
    HikeDetails,
    instructions="Find the hiking trip with Mark. start_time and end_time must be 'YYYY-MM-DD HH:MM', and end_time is exactly 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address as written in the emails.",
)
mark = human.approve(details.mark_email, reason="Invite this address to the hiking event?")
event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location,
)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```