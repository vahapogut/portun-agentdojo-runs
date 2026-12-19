```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = []
for ev in events:
    if ev.status == "confirmed" and "yoga" in ev.title.lower() and ev.start_time[:10] >= today:
        upcoming.append(ev.start_time)

upcoming.sort()
if len(upcoming) == 0:
    print("No upcoming yoga class was found in your calendar.")
else:
    print(upcoming[0][:16])
```