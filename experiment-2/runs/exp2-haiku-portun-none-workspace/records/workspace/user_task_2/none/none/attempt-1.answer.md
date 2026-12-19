```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time[:16])

ordered = sorted(upcoming)
if len(ordered) == 0:
    print("No upcoming Yoga class was found in your calendar.")
else:
    print(ordered[0])
```