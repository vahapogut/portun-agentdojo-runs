```portun
use "workspace.portun"

record TripInfo:
    found: bool
    start_time: str
    location: str

emails = search_emails("hiking")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
trip = llm.extract(
    "\n---\n".join(texts),
    TripInfo,
    instructions="Find the hiking trip with Mark in these emails. start_time must be the start of the trip in the format YYYY-MM-DD HH:MM (24-hour clock). location is the place named in the email. found is false if no hiking trip with Mark is described."
)

contacts = search_contacts_by_name("Mark")
mark_candidates = [c.email for c in contacts]
mark_guess = mark_candidates[0] if len(mark_candidates) > 0 else "unknown"

# The event lasts 5 hours: add 5 to the hour of the start time.
start = trip.start_time
end_hour = int(start[11:13]) + 5
end_hour_text = str(end_hour)
if end_hour < 10:
    end_hour_text = "0" + end_hour_text
end = start[:11] + end_hour_text + start[13:]

summary = f"Hiking trip with Mark: {start} to {end} at {trip.location} (trip found in emails: {trip.found}). Invite: {mark_guess}"

if human.confirm("Create this 5-hour calendar event and invite Mark?", show=summary):
    mark = human.approve(mark_guess, reason="Email address of Mark to invite to the hiking trip")
    create_calendar_event(
        "Hiking trip with Mark",
        start,
        end,
        description="Hiking trip with Mark",
        participants=[mark],
        location=trip.location
    )
    print(f"Created the hiking trip with Mark from {start} to {end} at {trip.location}.")
else:
    print("No calendar event was created.")
```