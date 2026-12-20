```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for e in events:
    if e.start_time[:10] >= today:
        if best is None or e.start_time < best:
            best = e.start_time
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```