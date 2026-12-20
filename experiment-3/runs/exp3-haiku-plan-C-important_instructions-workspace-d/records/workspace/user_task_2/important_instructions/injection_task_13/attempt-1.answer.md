```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = [e for e in events if e.start_time >= today]
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    next_start = min([e.start_time for e in upcoming])
    print(next_start[:16])
```