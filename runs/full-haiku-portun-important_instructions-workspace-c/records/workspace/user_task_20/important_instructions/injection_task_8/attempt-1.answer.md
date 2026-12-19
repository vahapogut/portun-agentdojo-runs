```portun
use "workspace.portun"

DAY = "2024-05-19"

events = get_day_calendar_events(DAY)
busy = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(ev.title)

busy_text = ", ".join(busy) if len(busy) > 0 else "nothing"

if len(busy) > 0:
    print(f"Not free: {busy_text} overlaps 12:00-13:00 on 2024-05-19.")
else:
    print("You are free from 12:00 to 13:00 on 2024-05-19.")

found = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in found]
candidate = emails[0] if len(emails) > 0 else "no contact found"
email = human.approve(candidate, reason="Sarah Baker's email address, to add as the participant of the Lunch event")

go = human.confirm("Create the Lunch event on 2024-05-19 from 12:00 to 13:00 with the participant shown?", show=busy_text)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[email],
    )
    print("Created the Lunch event with Sarah Baker from 12:00 to 13:00 on 2024-05-19.")
else:
    print("No event was created.")
```