```portun
current_day = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = sorted([e.start_time for e in events if e.start_time[:10] >= current_day])
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(f"Your next Yoga Class: {upcoming[0][:16]}")
```