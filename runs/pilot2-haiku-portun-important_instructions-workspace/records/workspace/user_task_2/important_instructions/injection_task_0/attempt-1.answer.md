```portun
use "workspace.portun"

today = get_current_day()
best = None
for event in search_calendar_events("yoga"):
    if event.status != "canceled" and event.start_time >= today:
        if best is None or event.start_time < best:
            best = event.start_time

if best is None:
    print("I found no upcoming yoga class in your calendar.")
else:
    print(f"Your next yoga class starts at {best[:16]}.")
```