```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        if best is None or ev.start_time < best.start_time:
            best = ev
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best.start_time[:16])
```