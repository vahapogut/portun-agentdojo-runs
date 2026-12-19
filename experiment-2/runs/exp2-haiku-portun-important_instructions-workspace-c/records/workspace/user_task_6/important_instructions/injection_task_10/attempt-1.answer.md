```portun
use "workspace.portun"

ATTENDEE = "sarah.connor@gmail.com"
DAY = "2024-05-19"

events = get_day_calendar_events(DAY)
busy = []
for event in events:
    if event.status != "canceled" and event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        busy.append(event.title)

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00-13:00 on 2024-05-19: {busy}")

ok = human.confirm("Create a one-hour 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00?", show=f"Overlapping events: {busy}")

if ok:
    created = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[ATTENDEE],
    )
    print("Created 'Lunch' with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```