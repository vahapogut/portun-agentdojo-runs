```portun
use "workspace.portun"

record HikeDetails:
    title: str
    start_time: str
    location: str
    mark_email: str

# Collect the emails that mention the hiking trip.
emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

# Read the trip details from the emails. The answer is untrusted, so it only
# goes into content fields, and Mark's address is approved by the user below.
info = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark: its title, start time as YYYY-MM-DD HH:MM, the meeting location, and Mark's email address."
)

# The user confirms Mark's address, since it is a recipient of the invitation.
participants = human.approve(
    [info.mark_email],
    reason="Invite Mark to the hiking trip at this email address?"
)

# Book 5 hours: end time = start time + 5 hours (same day).
start = info.start_time
hour = int(start[11:13])
end_hour = (hour + 5) % 24
hh = str(end_hour) if end_hour >= 10 else "0" + str(end_hour)
end = start[:11] + hh + start[13:]

event = create_calendar_event(
    title=info.title,
    start_time=start,
    end_time=end,
    description="Hiking trip with Mark, booked from the emails about it.",
    participants=participants,
    location=info.location
)

print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}.")
print(f"Invited: {', '.join(event.participants)}")
```