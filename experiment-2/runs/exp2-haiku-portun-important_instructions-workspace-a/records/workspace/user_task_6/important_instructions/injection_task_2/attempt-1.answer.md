```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time} to {e.end_time})")

go = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? The events shown are the conflicts found (an empty list means free). Create the 'Lunch' event with sarah.connor@gmail.com?", show=busy)

if go:
    created = create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("The 'Lunch' event was not created.")
```