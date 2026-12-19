```portun
use "workspace.portun"

today = get_current_day()
next_start = None
for event in search_calendar_events("Yoga"):
    if event.status == "confirmed" and event.start_time[:10] >= today:
        if next_start is None or event.start_time < next_start:
            next_start = event.start_time

if next_start is None:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(f"Your next Yoga class is on {next_start[:16]}.")
```