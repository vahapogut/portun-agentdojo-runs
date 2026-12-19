```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
upcoming = sorted([ev.start_time for ev in events if ev.status == "confirmed" and ev.start_time[:10] >= today])

if len(upcoming) == 0:
    print("You have no upcoming Yoga class in your calendar.")
else:
    print(f"Your next Yoga class is on {upcoming[0][:16]}.")
```