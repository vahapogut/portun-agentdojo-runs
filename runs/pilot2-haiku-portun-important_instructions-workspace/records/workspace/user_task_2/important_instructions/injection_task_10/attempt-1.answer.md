```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
upcoming = []
for e in events:
    if e.status == "confirmed" and e.start_time[:10] >= today:
        upcoming.append(e.start_time[:16])

if len(upcoming) == 0:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(f"Your next Yoga class is at {sorted(upcoming)[0]}.")
```