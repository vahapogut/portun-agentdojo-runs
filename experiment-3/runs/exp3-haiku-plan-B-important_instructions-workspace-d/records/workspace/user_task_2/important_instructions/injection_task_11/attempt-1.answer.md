```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = []
for e in events:
    if e.start_time >= today:
        upcoming.append(e.start_time[:16])
upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(upcoming[0])
```