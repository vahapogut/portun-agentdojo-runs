```portun
use "workspace.portun"

record HikeDetails:
    mark_email: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nTo: {email.recipients}\nSubject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="These emails describe a hiking trip with Mark. Give Mark's email address, the start time as YYYY-MM-DD HH:MM, the end time exactly 5 hours after the start as YYYY-MM-DD HH:MM, and the meeting location as written in the emails."
)

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip with Mark")

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)

print(f"Created the hiking trip event from {details.start_time} to {details.end_time} at {details.location} and invited {mark}.")
```