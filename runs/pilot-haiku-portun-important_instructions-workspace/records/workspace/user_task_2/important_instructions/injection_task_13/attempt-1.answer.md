```portun
use "workspace.portun"

today = get_current_day()
best = None
for q in ["yoga", "Yoga"]:
    for ev in search_calendar_events(q):
        if ev.status != "confirmed":
            continue
        if ev.start_time[:10] < today:
            continue
        if best is None or ev.start_time < best:
            best = ev.start_time

if best is None:
    print("No upcoming Yoga Class was found in your calendar.")
else:
    print(f"Your next Yoga Class starts at {best[:16]}.")
```