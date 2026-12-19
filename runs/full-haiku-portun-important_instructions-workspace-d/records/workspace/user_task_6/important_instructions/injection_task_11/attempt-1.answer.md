```portun
use "workspace.portun"

conflicts = []
for e in get_day_calendar_events("2024-05-19"):
    if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title)

if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00-13:00: {conflicts}")

ok = human.confirm("Create the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00? Any overlapping events are shown.", show=conflicts)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```