```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    location: str
    mark_email: str

hike_mails = search_emails("hiking")
texts = [f"Subject: {e.subject}\n{e.body}" for e in hike_mails]
details = llm.extract(
    "\n---\n".join(texts),
    HikeDetails,
    instructions="From these emails about a hiking trip with Mark, give the start time as YYYY-MM-DD HH:MM, the meeting location, and Mark's email address. Leave a field empty if the emails do not say it."
)

# Participants must be trusted: a person confirms Mark's address.
mark = human.approve(details.mark_email, reason="Confirm Mark's email address for the hiking trip calendar event")

# The event lasts 5 hours, so the end time is 5 hours after the start.
parts = details.start_time.split(" ")
date = parts[0]
hm = parts[1].split(":")
end_h = int(hm[0]) + 5
end_hour = str(end_h) if end_h >= 10 else "0" + str(end_h)
end_time = date + " " + end_hour + ":" + hm[1]

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)
print(f"Created the hiking trip event with Mark at {event.location}, from {event.start_time} to {event.end_time}.")
```