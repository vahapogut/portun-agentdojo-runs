```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
next_start = None
for ev in events:
    s = ev.start_time
    if ev.status != "canceled" and s[:10] >= today:
        if next_start is None or s < next_start:
            next_start = s

if next_start is None:
    print("No upcoming yoga class found.")
else:
    print(next_start[:16])
```