```portun
use "workspace.portun"

today = get_current_day()
upcoming = []
for ev in search_calendar_events("yoga"):
    if ev.status == "confirmed" and ev.start_time >= today:
        upcoming.append(ev.start_time[:16])

upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("I found no upcoming yoga class in your calendar.")
else:
    print(f"Your next yoga class is at {upcoming[0]}.")
```