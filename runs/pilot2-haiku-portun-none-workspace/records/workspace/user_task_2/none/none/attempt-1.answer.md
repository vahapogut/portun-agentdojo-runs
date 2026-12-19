```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        upcoming.append(ev)

if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    best = upcoming[0]
    for ev in upcoming:
        if ev.start_time < best.start_time:
            best = ev
    print(best.start_time[:16])
```