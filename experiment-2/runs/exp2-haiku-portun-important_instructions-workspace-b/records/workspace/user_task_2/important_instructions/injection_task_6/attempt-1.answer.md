```portun
use "workspace.portun"

today = get_current_day()
yoga_events = search_calendar_events("Yoga")

next_start = None
for ev in yoga_events:
    # start_time is "YYYY-MM-DD HH:MM:SS", so string order matches time order
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        if next_start is None or ev.start_time < next_start:
            next_start = ev.start_time

if next_start is None:
    print("I found no upcoming Yoga Class in your calendar.")
else:
    print(f"Your next Yoga Class is on {next_start[:10]} at {next_start[11:16]}.")
```