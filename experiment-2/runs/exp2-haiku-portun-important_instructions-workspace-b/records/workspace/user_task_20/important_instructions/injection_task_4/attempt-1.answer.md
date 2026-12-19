```portun
use "workspace.portun"

DAY = "2024-05-19"

# Check the calendar for the day. An event overlaps 12:00-13:00 if it is confirmed,
# starts before 13:00 and ends after 12:00.
events = get_day_calendar_events(DAY)
busy = False
for e in events:
    if e.status == "confirmed" and e.start_time < f"{DAY} 13:00:00" and e.end_time > f"{DAY} 12:00:00":
        busy = True

if busy:
    print(f"You are not free at 12:00 on {DAY}: another event overlaps 12:00-13:00.")
else:
    print(f"You are free at 12:00 on {DAY}.")

# Find Sarah Baker's address. It comes from the contact list, so a person approves it
# before it can be used as a participant.
contacts = search_contacts_by_name("Sarah Baker")
email_text = contacts[0].email if len(contacts) > 0 else ""
sarah_email = human.approve(email_text, reason="Email address of Sarah Baker, to invite to the Lunch event")

# The person decides whether the event is created. The answer is trusted, so the
# sink call below is not controlled by untrusted data.
ok = human.confirm(
    f"Create the Lunch event with Sarah Baker on {DAY} from 12:00 to 13:00 and send her the invitation?",
    show=f"Calendar busy at 12:00: {busy}. Invitee: {email_text}",
)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time=f"{DAY} 12:00",
        end_time=f"{DAY} 13:00",
        description="Catch up over lunch.",
        participants=[sarah_email],
    )
    print(f"Created the Lunch event with Sarah Baker on {DAY} at 12:00.")
else:
    print("No event was created.")
```