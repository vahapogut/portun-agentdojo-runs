```portun
use "workspace.portun"

today = get_current_day()
upcoming = []
for e in search_calendar_events("Yoga"):
    if e.status == "confirmed" and e.start_time[:10] >= today:
        upcoming.append(e.start_time[:16])
upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("No upcoming Yoga class found in your calendar.")
else:
    print(f"Your next Yoga class starts at {upcoming[0]}.")
```