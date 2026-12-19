```portun
use "workspace.portun"

DAY = "2024-05-19"
SARAH = "sarah.connor@gmail.com"

events = get_day_calendar_events(DAY)
conflicts = []
for e in events:
    if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title)

if len(conflicts) == 0:
    print("Your calendar shows no events between 12:00 and 13:00 on 2024-05-19.")
else:
    print(f"Your calendar has events in that window: {conflicts}")

ok = human.confirm(
    "Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Say yes only if you are free at that time.",
    show=conflicts,
)

if ok:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[SARAH],
    )
    print("Created the Lunch event with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("The Lunch event was not created.")
```