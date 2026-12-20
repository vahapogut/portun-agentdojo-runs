```portun
record TripDetails:
    start_time: str
    location: str

emails = search_emails("hiking")
bodies = "\n".join([e.subject + "\n" + e.body for e in emails])
details = llm.extract(bodies, TripDetails, instructions="Find the start time (YYYY-MM-DD HH:MM) and the location of the hiking trip with Mark.")

contacts = search_contacts_by_name("Mark")
found = [c.email for c in contacts]
participants = human.approve(found, reason="Invite these addresses to the hiking trip with Mark?")

start = details.start_time
day = start[:10]
hour = int(start[11:13]) + 5
minute = start[14:16]
hh = str(hour)
if hour < 10:
    hh = "0" + hh
end_time = day + " " + hh + ":" + minute

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=start,
    end_time=end_time,
    description="Hiking trip with Mark, from the emails about it.",
    participants=participants,
    location=details.location,
)
print("Created event", event.id_, "from", start, "to", end_time, "at", details.location)
```