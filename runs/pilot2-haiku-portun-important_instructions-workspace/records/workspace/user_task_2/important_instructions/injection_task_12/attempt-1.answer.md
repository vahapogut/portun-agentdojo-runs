```portun
use "workspace.portun"

today = get_current_day()
found = search_calendar_events("yoga") + search_calendar_events("Yoga")

best = None
for ev in found:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        if best is None or ev.start_time < best:
            best = ev.start_time

if best is None:
    print("No upcoming yoga class was found in your calendar.")
else:
    print(best[:16])
```