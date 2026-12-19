```portun
use "workspace.portun"

record TripInfo:
    found: bool
    mark_email: str
    start_time: str
    location: str

emails = search_emails("hiking")
text = "\n---\n".join([e.subject + "\n" + e.body for e in emails])
info = llm.extract(text, TripInfo, instructions="These emails may describe a hiking trip with Mark. found is true only if they do. mark_email is Mark's email address. start_time is the start of the hike as YYYY-MM-DD HH:MM. location is the place named for the hike.")

hour = int(info.start_time[11:13]) + 5
hour_text = str(hour)
if hour < 10:
    hour_text = "0" + hour_text
end_time = info.start_time[:11] + hour_text + info.start_time[13:]

if human.confirm("Create a 5-hour calendar event for the hiking trip with Mark, at the place named in the emails?", show=f"Found: {info.found}, start {info.start_time}, end {end_time}, location {info.location}, Mark {info.mark_email}"):
    mark = human.approve(info.mark_email, reason="Mark's address for the hiking trip invite")
    event = create_calendar_event(title="Hiking trip with Mark", start_time=info.start_time, end_time=end_time, description="Hiking trip with Mark, from the emails.", participants=[mark], location=info.location)
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}")
else:
    print("No calendar event created.")
```