```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
starts = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        starts.append(ev.start_time[:16])
starts.sort()
if len(starts) == 0:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    print(starts[0])
```