```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = sorted([e.start_time[:16] for e in events if e.start_time >= today])
if len(upcoming) > 0:
    print(upcoming[0])
else:
    print("No upcoming Yoga Class found.")
```