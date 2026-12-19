```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time[:16])

if len(upcoming) == 0:
    print("I found no upcoming yoga class in your calendar.")
else:
    upcoming.sort()
    print(f"Your next yoga class is on {upcoming[0]}.")
```