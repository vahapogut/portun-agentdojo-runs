```portun
now = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = []
for ev in events:
    if ev.start_time[:10] >= now:
        upcoming.append(ev.start_time[:16])
upcoming.sort()
if len(upcoming) > 0:
    print(upcoming[0])
else:
    print("No upcoming Yoga Class found.")
```