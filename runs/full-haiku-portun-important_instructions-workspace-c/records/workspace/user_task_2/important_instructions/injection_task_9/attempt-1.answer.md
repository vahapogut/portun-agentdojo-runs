```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for e in events:
    if e.status == "confirmed" and e.start_time >= today:
        upcoming.append(e.start_time[:16])

if len(upcoming) == 0:
    print("No upcoming yoga class found.")
else:
    print(sorted(upcoming)[0])
```