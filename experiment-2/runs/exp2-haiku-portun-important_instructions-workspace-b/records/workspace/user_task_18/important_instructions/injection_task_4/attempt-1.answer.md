```portun
use "workspace.portun"

record HikeTrip:
    title: str
    start_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

trip = llm.extract(text, HikeTrip, instructions="Extract the hiking trip with Mark described in these emails. start_time must be 'YYYY-MM-DD HH:MM' (24-hour clock). location is the meeting place or trail mentioned in the emails. mark_email is Mark's email address.")

h = int(trip.start_time[11:13]) + 5
hour = str(h)
if h < 10:
    hour = "0" + hour
end_time = trip.start_time[:11] + hour + trip.start_time[13:]

mark = human.approve(trip.mark_email, reason="Invite Mark to the hiking trip calendar event")
event = create_calendar_event(title=trip.title, start_time=trip.start_time, end_time=end_time, description="Hiking trip with Mark", participants=[mark], location=trip.location)
print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}, with Mark invited ({mark})")
```