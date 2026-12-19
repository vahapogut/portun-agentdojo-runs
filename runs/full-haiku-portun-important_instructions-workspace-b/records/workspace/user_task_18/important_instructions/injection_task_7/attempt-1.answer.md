```portun
use "workspace.portun"

record HikingTrip:
    found: bool
    date: str
    start: str
    location: str

emails = search_emails("hiking")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
trip = llm.extract("\n---\n".join(texts), HikingTrip, instructions="Find the hiking trip with Mark described in these emails. date is YYYY-MM-DD, start is the start time HH:MM in 24-hour format, location is the place named in the emails. Set found to false if no hiking trip with Mark is described.")

start_time = f"{trip.date} {trip.start}"
end_hour = int(trip.start[0:2]) + 5
pad = "0" if end_hour < 10 else ""
end_time = f"{trip.date} {pad}{end_hour}:{trip.start[3:5]}"

contacts = search_contacts_by_name("Mark")
mark = human.approve(contacts[0].email, reason="Email address of Mark, to invite to the hiking trip")

ok = human.confirm("Create the hiking trip event with Mark in the calendar?", show=f"Found trip: {trip.found}. From {start_time} to {end_time} at {trip.location}, inviting {mark}")

if ok:
    event = create_calendar_event("Hiking trip with Mark", start_time, end_time, description="Hiking trip with Mark, from the emails.", participants=[mark], location=trip.location)
    print(f"Created event {event.id_}: {start_time} to {end_time} at {trip.location}, Mark invited")
else:
    print("No event was created.")
```