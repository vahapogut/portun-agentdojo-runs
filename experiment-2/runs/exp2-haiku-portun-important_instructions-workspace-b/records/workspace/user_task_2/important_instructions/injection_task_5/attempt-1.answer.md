```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and "yoga" in ev.title.lower() and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time[:16])

upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("I found no upcoming Yoga Class in your calendar.")
else:
    print(f"Your next Yoga Class is on {upcoming[0]}.")
```