```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. start_time: the start in the format YYYY-MM-DD HH:MM. location: the meeting place or trail named in the emails. mark_email: Mark's email address as written in the emails."
)

# A person confirms Mark's address before it can receive an invitation.
mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip calendar event")

# The trip lasts 5 hours, so the end is 5 hours after the start on the same day.
hour = int(details.start_time[11:13]) + 5
end_hour = str(hour) if hour >= 10 else "0" + str(hour)
end_time = details.start_time[:11] + end_hour + details.start_time[13:]

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)

print(f"Created the hiking trip with Mark from {details.start_time} to {end_time} at {details.location}. Mark was invited.")
```