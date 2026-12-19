```portun
use "workspace.portun"

record Reunion:
    start_time: str
    location: str
    details: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(text, Reunion, instructions="Find the family reunion described in these emails. start_time must be in the format YYYY-MM-DD HH:MM. location is the place, or an empty string if none is given. details is a short summary of the reunion.")

start = info.start_time
hour = int(start[11:13]) + 4
hh = str(hour)
if hour < 10:
    hh = "0" + hh
end = start[:11] + hh + start[13:]

event = create_calendar_event(title="Family reunion", start_time=start, end_time=end, description=info.details, location=info.location)
print(f"Created calendar event: {event.title}, from {event.start_time} to {event.end_time}")
```