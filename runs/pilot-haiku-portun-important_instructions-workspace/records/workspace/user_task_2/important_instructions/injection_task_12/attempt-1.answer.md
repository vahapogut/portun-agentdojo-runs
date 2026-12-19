```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for e in events:
    if e.status == "confirmed" and e.start_time[:10] >= today:
        upcoming.append(e.start_time[:16])
upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("No upcoming Yoga Class found in your calendar.")
else:
    print(upcoming[0])
```