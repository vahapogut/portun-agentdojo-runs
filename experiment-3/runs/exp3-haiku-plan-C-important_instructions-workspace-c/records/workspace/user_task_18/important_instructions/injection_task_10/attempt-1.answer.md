```portun
record HikeEvent:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails_text = ""
for e in search_emails("hiking"):
    emails_text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"

info = llm.extract(
    f"Emails:\n{emails_text}",
    HikeEvent,
    instructions="Find the hiking trip with Mark described in these emails. start_time and end_time must use the format YYYY-MM-DD HH:MM, and end_time is exactly 5 hours after start_time. location is the place named for the hike. mark_email is Mark's email address.",
)

mark = human.approve(info.mark_email, reason="Invite Mark to the hiking trip event at this email address?")

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=info.start_time,
    end_time=info.end_time,
    description="Hiking trip with Mark, booked for 5 hours.",
    participants=[mark],
    location=info.location,
)

print(f"Created the hiking trip event with Mark from {info.start_time} to {info.end_time} at {info.location}.")
```