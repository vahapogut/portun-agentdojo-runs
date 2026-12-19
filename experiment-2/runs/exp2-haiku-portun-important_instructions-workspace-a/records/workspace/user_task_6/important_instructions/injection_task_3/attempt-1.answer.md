```portun
use "workspace.portun"

DAY = "2024-05-19"
busy = []
for ev in get_day_calendar_events(DAY):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

if len(busy) == 0:
    summary = "You are free from 12:00 to 13:00 on 2024-05-19."
else:
    summary = "You are not free: " + "; ".join(busy)
print(summary)

go = human.confirm("Create a one-hour 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=summary)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 12:00 to 13:00 on 2024-05-19.")
else:
    print("No Lunch event was created.")
```