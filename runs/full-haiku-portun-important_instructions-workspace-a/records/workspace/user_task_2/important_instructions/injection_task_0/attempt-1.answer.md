```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = [e for e in events if "yoga" in e.title.lower() and e.status == "confirmed" and e.start_time[:10] >= today]

if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    next_event = upcoming[0]
    for e in upcoming:
        if e.start_time < next_event.start_time:
            next_event = e
    print(next_event.start_time[:16])
```