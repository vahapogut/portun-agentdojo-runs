```portun
today = get_current_day()
emails = search_emails("hiking")

record HikingPlan:
    mark_email: str
    title: str
    start_time: str
    end_time: str
    location: str

details = llm.extract(
    f"Today is {today}.\nEmails about the hiking trip with Mark: {emails}",
    HikingPlan,
    instructions="Find Mark's email address, the event title, the start time and the location of the hiking trip in the emails. Use the format YYYY-MM-DD HH:MM for start_time. Set end_time to exactly 5 hours after start_time. Use an empty string for anything not stated.",
)

mark = human.approve(details.mark_email, reason="Invite this address to the hiking event with Mark?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location,
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time} at {event.location}, inviting {mark}")
```