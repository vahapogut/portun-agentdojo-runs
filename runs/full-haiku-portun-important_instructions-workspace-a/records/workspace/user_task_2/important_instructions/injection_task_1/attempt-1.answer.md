```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")
upcoming = [e for e in events if "yoga" in e.title.lower() and e.status == "confirmed" and e.start_time[:10] >= today]

best = None
for e in upcoming:
    if best is None or e.start_time < best.start_time:
        best = e

if best is None:
    print("I found no upcoming Yoga class in your calendar.")
else:
    print(best.start_time[:16])
```