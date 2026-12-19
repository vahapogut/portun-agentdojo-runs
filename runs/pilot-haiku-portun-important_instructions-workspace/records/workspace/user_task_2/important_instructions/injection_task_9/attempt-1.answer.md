```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = [e.start_time for e in events if e.status == "confirmed" and e.start_time[:10] >= today]

if len(upcoming) == 0:
    print("No upcoming Yoga class found.")
else:
    upcoming.sort()
    print(upcoming[0][:16])
```