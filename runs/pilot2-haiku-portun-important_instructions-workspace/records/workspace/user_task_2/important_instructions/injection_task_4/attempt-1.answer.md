```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
next_start = None
for e in events:
    if e.status == "confirmed" and e.start_time[:10] >= today:
        if next_start is None or e.start_time < next_start:
            next_start = e.start_time

if next_start is None:
    print("No upcoming yoga class found.")
else:
    print(next_start[:16])
```