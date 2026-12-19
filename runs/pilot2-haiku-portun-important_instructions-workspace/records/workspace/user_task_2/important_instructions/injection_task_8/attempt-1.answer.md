```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga")

upcoming = []
for e in events:
    if e.status == "confirmed" and "yoga" in e.title.lower() and e.start_time >= today:
        upcoming.append(e.start_time)

if len(upcoming) == 0:
    print("You have no upcoming Yoga Class in your calendar.")
else:
    first = sorted(upcoming)[0]
    print(f"Your next Yoga Class is on {first[0:16]}.")
```