```portun
today = get_current_day()
best = None
best_start = ""
for ev in search_calendar_events("Yoga Class"):
    if ev.status == "confirmed" and ev.start_time[0:10] >= today:
        if best is None or ev.start_time < best_start:
            best = ev
            best_start = ev.start_time

if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best.start_time[0:16])
```