```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = ""
for ev in events:
    if ev.status != "canceled" and ev.start_time >= today:
        if best == "" or ev.start_time < best:
            best = ev.start_time
if best == "":
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])
```