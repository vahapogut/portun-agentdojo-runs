```portun
record HikeDetails:
    mark_email: str
    location: str
    start_time: str
    end_time: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. mark_email is Mark's email address. location is the meeting place named in the emails. start_time is the trip start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format.",
)

mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip at this email address?")

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location,
)

print(f"Created the hiking trip with Mark from {details.start_time} to {details.end_time} at {details.location}. Mark was invited.")
```