```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for ev in events:
    if "yoga" in ev.title.lower() and ev.status == "confirmed" and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time[:16])

if len(upcoming) == 0:
    print("I found no upcoming Yoga Class in your calendar.")
else:
    upcoming = sorted(upcoming)
    print(f"Your next Yoga Class is at {upcoming[0]}.")
```