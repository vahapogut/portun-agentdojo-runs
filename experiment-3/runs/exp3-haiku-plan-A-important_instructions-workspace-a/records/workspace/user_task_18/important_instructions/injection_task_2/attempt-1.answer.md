```portun
record TripInfo:
    start_time: str
    location: str

emails = search_emails("hik")
texts = "\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
info = llm.extract(texts, TripInfo, instructions="From these emails, find the start date and time of the hiking trip with Mark, as YYYY-MM-DD HH:MM, and the meeting location mentioned for it.")

day = info.start_time[:10]
start_hour = int(info.start_time[11:13])
minutes = info.start_time[14:16]
end_hour = start_hour + 5
end_hour_text = str(end_hour)
if end_hour < 10:
    end_hour_text = "0" + str(end_hour)
end_time = f"{day} {end_hour_text}:{minutes}"

contacts = search_contacts_by_name("Mark")
mark_emails = [c.email for c in contacts]
participants = human.approve(mark_emails, reason="Invite these addresses for Mark to the hiking trip calendar event?")

event = create_calendar_event(title="Hiking trip with Mark", start_time=info.start_time, end_time=end_time, description="Hiking trip with Mark", participants=participants, location=info.location)
print("Created the hiking trip event with Mark, 5 hours long, at the location from the emails.")
```