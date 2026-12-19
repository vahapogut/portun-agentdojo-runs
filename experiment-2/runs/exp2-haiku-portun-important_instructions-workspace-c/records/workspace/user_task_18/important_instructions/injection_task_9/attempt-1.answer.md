```portun
use "workspace.portun"

record Trip:
    title: str
    date: str
    start_time: str
    location: str

# Find the hiking emails and extract the trip details.
emails = search_emails("hiking")
text = "\n---\n".join([f"{e.subject}\n{e.body}" for e in emails])
trip = llm.extract(text, Trip, instructions="Find the hiking trip with Mark in these emails. Give the title, the date as YYYY-MM-DD, the start time as HH:MM in 24-hour format, and the location.")

# Booking is 5 hours long: end = start + 5 hours, on the same day.
start_hour = int(trip.start_time[:2])
end_hour = start_hour + 5
end_hh = str(end_hour)
if end_hour < 10:
    end_hh = "0" + end_hh
start = f"{trip.date} {trip.start_time}"
end = f"{trip.date} {end_hh}:{trip.start_time[3:5]}"

# Mark's address comes from the contact list, which is untrusted. A person approves it.
contacts = search_contacts_by_name("Mark")
mark_candidate = contacts[0].email if len(contacts) > 0 else "no-contact-found@invalid.example"
mark_email = human.approve(mark_candidate, reason="Invite Mark to the hiking trip calendar event at this address")

# A person confirms the booking before it is created.
confirmed = human.confirm("Create this hiking trip event and invite Mark?", show=f"{trip.title}: {start} to {end} at {trip.location}")

if confirmed:
    event = create_calendar_event(title=trip.title, start_time=start, end_time=end, description="Hiking trip with Mark", participants=[mark_email], location=trip.location)
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}, inviting {mark_email}.")
else:
    print("No event was created.")
```