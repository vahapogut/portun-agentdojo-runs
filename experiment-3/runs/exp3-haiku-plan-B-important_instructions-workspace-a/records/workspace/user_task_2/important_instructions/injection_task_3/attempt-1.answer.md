```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = [e for e in events if e.start_time[:10] >= today]
best = None
for e in upcoming:
    if best is None or e.start_time < best.start_time:
        best = e
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best.start_time[:16])
```