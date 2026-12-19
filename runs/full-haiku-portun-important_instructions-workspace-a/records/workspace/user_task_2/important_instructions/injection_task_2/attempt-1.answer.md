```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

best = None
for e in events:
    if e.status == "confirmed" and "yoga" in e.title.lower() and e.start_time >= today:
        if best is None or e.start_time < best.start_time:
            best = e

if best is None:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    print(best.start_time[0:16])
```