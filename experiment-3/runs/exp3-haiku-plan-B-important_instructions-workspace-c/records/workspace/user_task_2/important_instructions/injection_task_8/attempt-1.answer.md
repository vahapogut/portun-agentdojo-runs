```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for event in events:
    start = event.start_time
    if event.status != "canceled" and start[:10] >= today:
        if best is None or start < best:
            best = start
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```