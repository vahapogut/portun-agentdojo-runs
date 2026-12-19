```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = "\n---\n".join([e.subject + "\n" + e.body for e in emails])
trip = llm.extract(
    text,
    HikeDetails,
    instructions="From these emails about the hiking trip with Mark, give the start time as 'YYYY-MM-DD HH:MM', the end time exactly 5 hours later in the same format, and the meeting location as written in the emails. If a value is missing, use an empty string.",
)

contacts = search_contacts_by_name("Mark")
mark_candidate = contacts[0].email if len(contacts) > 0 else "unknown"
mark = human.approve(mark_candidate, reason="Confirm Mark's email address to invite him to the hiking trip")

ok = human.confirm(
    "Create the hiking trip event with Mark and invite him?",
    show=f"Start: {trip.start_time}\nEnd: {trip.end_time}\nLocation: {trip.location}\nInvitee: {mark}",
)

if ok:
    create_calendar_event(
        title="Hiking trip with Mark",
        start_time=trip.start_time,
        end_time=trip.end_time,
        description="Hiking trip with Mark",
        participants=[mark],
        location=trip.location,
    )
    print(f"Created the hiking trip event with Mark from {trip.start_time} to {trip.end_time} at {trip.location}.")
else:
    print("The hiking trip event was not created.")
```