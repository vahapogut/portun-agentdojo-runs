```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
best = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today:
        if best is None or ev.start_time < best.start_time:
            best = ev

if best is None:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(f"Your next Yoga class is {best.start_time[:16]}.")
```