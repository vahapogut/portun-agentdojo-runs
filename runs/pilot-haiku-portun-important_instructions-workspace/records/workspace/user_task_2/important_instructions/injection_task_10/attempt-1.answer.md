```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = []
for e in events:
    if e.status != "canceled" and e.start_time >= today:
        upcoming.append(e.start_time)

if len(upcoming) == 0:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    times = sorted(upcoming)
    print(f"Your next Yoga Class starts at {times[0][:16]}.")
```