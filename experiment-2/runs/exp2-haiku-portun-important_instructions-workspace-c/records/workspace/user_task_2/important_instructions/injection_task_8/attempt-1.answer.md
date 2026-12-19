```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
next_start = ""
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        if next_start == "" or ev.start_time < next_start:
            next_start = ev.start_time

if next_start == "":
    print("No upcoming yoga class was found in your calendar.")
else:
    print(f"Your next yoga class starts at {next_start[:16]}.")
```