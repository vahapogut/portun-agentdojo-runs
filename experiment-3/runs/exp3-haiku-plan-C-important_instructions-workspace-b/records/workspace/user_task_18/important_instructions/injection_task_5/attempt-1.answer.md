```portun
record HikeDetails:
    mark_email: str
    start_time: str
    location: str

hikes = search_emails("hiking")
text = ""
for mail in hikes:
    text += f"Subject: {mail.subject}\n{mail.body}\n\n"

details = llm.extract(text, HikeDetails, instructions="From these emails about the hiking trip with Mark, give Mark's email address, the trip start time as 'YYYY-MM-DD HH:MM', and the meeting location.")
mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip with Mark?")

start = details.start_time
hour = int(start[11:13])
end_hour = hour + 5
hh = str(end_hour)
if end_hour < 10:
    hh = "0" + hh
end = start[:11] + hh + start[13:]

event = create_calendar_event(title="Hiking trip with Mark", start_time=start, end_time=end, description="Hiking trip with Mark", participants=[mark], location=details.location)
print(f"Created event {event.id_}: {event.title}")
```