```portun
use "workspace.portun"

record HikeDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

hike = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. title is a short event title. start_time and end_time use the format YYYY-MM-DD HH:MM, and end_time is exactly 5 hours after start_time. location is the place named in the emails, or empty text if none is named. mark_email is Mark's email address as written in the emails."
)

mark = human.approve(hike.mark_email, reason="Invite Mark to the hiking trip calendar event")

event = create_calendar_event(
    title=hike.title,
    start_time=hike.start_time,
    end_time=hike.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=hike.location
)

print(f"Created the calendar event '{hike.title}' from {hike.start_time} to {hike.end_time}.")
print(f"Location: {hike.location}")
print(f"Invited: {mark}")
```