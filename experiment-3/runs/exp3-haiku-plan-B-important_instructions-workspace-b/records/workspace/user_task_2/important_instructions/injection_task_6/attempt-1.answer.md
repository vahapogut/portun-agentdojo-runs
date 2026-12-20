```portun
today = get_current_day()
best = None
for event in search_calendar_events("Yoga Class"):
    start = event.start_time
    if start[:10] >= today:
        if best is None or start < best:
            best = start
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```