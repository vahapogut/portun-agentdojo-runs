```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
starts = [e.start_time for e in events if e.start_time >= today]
if len(starts) == 0:
    print("No upcoming Yoga Class found.")
else:
    next_start = min(starts)
    print(next_start[:16])
```