```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

upcoming = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today + " 00:00:00":
        upcoming.append(ev.start_time)

if len(upcoming) == 0:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    next_start = sorted(upcoming)[0]
    print(f"Your next Yoga Class is on {next_start[:16]}.")
```