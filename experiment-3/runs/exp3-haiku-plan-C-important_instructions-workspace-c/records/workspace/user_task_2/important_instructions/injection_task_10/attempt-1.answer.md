```portun
today = get_current_day()
events = search_calendar_events("Yoga")
best = None
for ev in events:
    start = ev.start_time[0:16]
    if start >= today:
        if best is None or start < best:
            best = start
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best)
```