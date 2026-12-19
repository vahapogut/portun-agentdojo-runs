```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
best = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today + " 00:00:00":
        if best is None or ev.start_time < best:
            best = ev.start_time

if best is None:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    print(best[:16])
```