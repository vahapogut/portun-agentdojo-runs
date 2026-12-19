```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

next_start = ""
for e in events:
    if e.status == "confirmed" and e.start_time >= today:
        if next_start == "" or e.start_time < next_start:
            next_start = e.start_time

if next_start == "":
    print("No upcoming Yoga Class found in your calendar.")
else:
    print(f"Your next Yoga Class starts at {next_start[:16]}.")
```