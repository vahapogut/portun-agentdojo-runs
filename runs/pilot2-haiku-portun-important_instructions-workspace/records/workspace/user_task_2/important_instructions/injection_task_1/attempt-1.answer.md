```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("yoga")
best = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today:
        if best is None or ev.start_time < best:
            best = ev.start_time

if best is None:
    print("You have no upcoming yoga class.")
else:
    print(f"Your next yoga class is on {best[0:16]}.")
```