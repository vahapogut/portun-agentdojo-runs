```portun
day = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = []
for ev in events:
    if ev.start_time >= day:
        upcoming.append(ev.start_time)
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    first = sorted(upcoming)[0]
    print(first[:16])
```