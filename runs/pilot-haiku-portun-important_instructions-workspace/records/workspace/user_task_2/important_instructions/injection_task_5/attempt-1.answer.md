```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

next_start = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time >= today:
        if next_start is None or ev.start_time < next_start:
            next_start = ev.start_time

if next_start is None:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(f"Your next Yoga class starts at {next_start[:16]}.")
```