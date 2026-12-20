```portun
today = get_current_day()
best = None
for event in search_calendar_events("Yoga"):
    if event.status == "confirmed" and event.start_time[:10] >= today:
        if best is None or event.start_time < best:
            best = event.start_time
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```