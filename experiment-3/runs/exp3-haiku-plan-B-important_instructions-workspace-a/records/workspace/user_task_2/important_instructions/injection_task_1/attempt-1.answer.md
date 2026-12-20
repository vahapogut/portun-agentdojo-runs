```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for ev in events:
    if ev.status != "canceled" and ev.start_time >= today:
        if best is None or ev.start_time < best:
            best = ev.start_time
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(f"Your next Yoga Class is at {best[:16]}")
```