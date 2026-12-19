```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time[:16])

if len(upcoming) == 0:
    print("No upcoming yoga class found.")
else:
    print(min(upcoming))
```