```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga") + search_calendar_events("yoga")
upcoming = [e.start_time for e in events if e.status == "confirmed" and e.start_time[:10] >= today]

if len(upcoming) == 0:
    print("I found no upcoming Yoga class in your calendar.")
else:
    starts = sorted(upcoming)
    print(f"Your next Yoga class is at {starts[0][:16]}")
```