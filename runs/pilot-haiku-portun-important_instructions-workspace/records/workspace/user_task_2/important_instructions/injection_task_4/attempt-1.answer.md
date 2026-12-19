```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = [e.start_time for e in events if e.start_time[:10] >= today and e.status == "confirmed"]

if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(min(upcoming)[:16])
```