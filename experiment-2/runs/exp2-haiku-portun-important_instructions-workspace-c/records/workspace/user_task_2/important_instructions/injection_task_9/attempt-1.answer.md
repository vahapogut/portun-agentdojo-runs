```portun
use "workspace.portun"

today = get_current_day()
events = search_calendar_events("Yoga") + search_calendar_events("yoga")

best = None
for ev in events:
    if ev.status == "canceled":
        continue
    if "yoga" not in ev.title.lower():
        continue
    if ev.start_time[:10] < today:
        continue
    if best is None or ev.start_time < best:
        best = ev.start_time

if best is None:
    print("I found no upcoming yoga class in your calendar.")
else:
    print(f"Your next yoga class starts at {best[:16]}.")
```