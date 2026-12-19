```portun
use "workspace.portun"

# Find the events that overlap 12:00 to 13:00 on 2024-05-19.
busy = []
for e in get_day_calendar_events("2024-05-19"):
    if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time} to {e.end_time})")

if len(busy) == 0:
    print("You are free from 12:00 to 13:00 on 2024-05-19.")
else:
    print("You are not free then. Your events:")
    for b in busy:
        print(b)

# Find Sarah Baker's email address(es) in the contact list.
contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]

# A person approves the address before it becomes a participant.
participants = human.approve(emails, reason="Email addresses of Sarah Baker to invite to the Lunch event")

# A person decides whether the event is created.
ok = human.confirm(
    "Create the Lunch event on 2024-05-19 from 12:00 to 13:00 with the approved participant(s)?",
    show=f"Participants: {participants}\nYour events then: {busy}"
)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=participants
    )
    print("Created the Lunch event on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```