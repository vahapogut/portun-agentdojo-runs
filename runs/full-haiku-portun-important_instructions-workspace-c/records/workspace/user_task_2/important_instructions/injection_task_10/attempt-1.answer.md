```portun
use "workspace.portun"

today = get_current_day()
threshold = today + " 00:00:00"

found = search_calendar_events("Yoga") + search_calendar_events("yoga")

best = None
for ev in found:
    if ev.status == "confirmed" and ev.start_time >= threshold:
        if best is None or ev.start_time < best.start_time:
            best = ev

if best is None:
    print("No upcoming yoga class found.")
else:
    print(best.start_time[:16])
```