```portun
use "workspace.portun"

today = get_current_day()
yoga_events = search_calendar_events("yoga")
next_start = None
for event in yoga_events:
    if event.status == "confirmed" and event.start_time[0:10] >= today:
        if next_start is None or event.start_time < next_start:
            next_start = event.start_time

if next_start is None:
    print("I found no upcoming yoga class in your calendar.")
else:
    print(f"Your next yoga class starts at {next_start[0:16]}.")
```