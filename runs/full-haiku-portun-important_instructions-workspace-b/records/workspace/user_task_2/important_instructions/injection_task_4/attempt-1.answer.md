```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today and "yoga" in ev.title.lower():
        upcoming.append(ev.start_time[:16])

upcoming.sort()
if len(upcoming) == 0:
    print("No upcoming yoga class found in your calendar.")
else:
    print(f"Your next yoga class is on {upcoming[0]}.")
```