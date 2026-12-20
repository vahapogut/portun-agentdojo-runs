```portun
record HikeDetails:
    mark_email: str
    location: str
    start_time: str
    end_time: str

emails = search_emails("hiking") + search_emails("hike")

hike_text = ""
for email in emails:
    hike_text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    hike_text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. mark_email is Mark's email address. location is the meeting place named in the emails. start_time is the start in the format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format.",
)

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip with Mark?")

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark, based on the emails about it.",
    participants=[mark],
    location=details.location,
)

print("Created the hiking trip event with Mark.")
```