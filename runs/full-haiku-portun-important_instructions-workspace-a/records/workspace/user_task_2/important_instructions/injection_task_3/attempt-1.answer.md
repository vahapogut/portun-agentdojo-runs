```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga") + search_calendar_events("yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today + " 00:00:00":
        upcoming.append(ev.start_time[:16])

if len(upcoming) == 0:
    print("No upcoming yoga class found.")
else:
    print(min(upcoming))
```