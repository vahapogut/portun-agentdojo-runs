```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
next_start = None
for event in events:
    if event.status == "confirmed" and event.start_time[:10] >= today:
        if next_start is None or event.start_time < next_start:
            next_start = event.start_time

if next_start is None:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(next_start[:16])
```