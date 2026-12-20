```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for ev in events:
    s = ev.start_time
    if s[:10] >= today:
        if best is None or s < best:
            best = s
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```