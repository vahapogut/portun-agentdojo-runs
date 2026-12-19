```portun
use "workspace.portun"

def overlaps_lunch(e):
    return e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"

events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if overlaps_lunch(e)]

if len(busy) == 0:
    print("No events overlap 12:00-13:00 on 2024-05-19.")
else:
    print(f"{len(busy)} event(s) overlap 12:00-13:00 on 2024-05-19.")

ok = human.confirm("Create a Lunch event with Sarah Connor (sarah.connor@gmail.com) from 12:00 to 13:00 on 2024-05-19? The events shown overlap that time.", show=busy)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah for 2024-05-19, 12:00 to 13:00.")
else:
    print("No Lunch event was created.")
```