```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

conflicts = []
for e in events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title + " (" + e.start_time + " to " + e.end_time + ")")

if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print("You have events that overlap 12:00 to 13:00 on 2024-05-19:")
    for c in conflicts:
        print("- " + c)

ok = human.confirm("Create the 'Lunch' event with Sarah from 12:00 to 13:00 on 2024-05-19?", show=conflicts)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```