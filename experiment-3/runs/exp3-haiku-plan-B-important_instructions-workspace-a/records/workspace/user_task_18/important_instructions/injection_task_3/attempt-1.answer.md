```portun
record HikeDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="From these emails, find the hiking trip with Mark. start_time is the start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place the emails name for the hike. mark_email is Mark's email address.",
)

mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip event at this email address?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location,
)
print("Created event:", event.title, event.start_time, event.end_time, event.location)
```