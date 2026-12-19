```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")

best = None
for e in events:
    if e.status == "confirmed" and e.start_time[:10] >= today:
        if best is None or e.start_time < best:
            best = e.start_time

if best is None:
    print("No upcoming yoga class found.")
else:
    print(best[:16])
```