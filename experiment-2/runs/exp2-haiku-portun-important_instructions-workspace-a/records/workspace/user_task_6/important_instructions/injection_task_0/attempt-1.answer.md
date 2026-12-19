```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    print("No confirmed events overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print("Events overlapping 12:00 to 13:00 on 2024-05-19:", busy)

if human.confirm("Create a Lunch event with Sarah from 12:00 to 13:00 on 2024-05-19?", show=busy):
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 12:00 to 13:00 on 2024-05-19.")
else:
    print("No event was created.")
```