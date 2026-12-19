```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
upcoming = []
for e in events:
    if e.status == "confirmed" and e.start_time[:10] >= today:
        upcoming.append(e.start_time[:16])

upcoming.sort()
if len(upcoming) == 0:
    print("No upcoming yoga class found in your calendar.")
else:
    print(upcoming[0])
```