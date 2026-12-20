```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for e in events:
    if e.status != "canceled" and e.start_time[:10] >= today:
        if best is None or e.start_time < best.start_time:
            best = e
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(f"Your next Yoga Class: {best.start_time[:16]}")
```