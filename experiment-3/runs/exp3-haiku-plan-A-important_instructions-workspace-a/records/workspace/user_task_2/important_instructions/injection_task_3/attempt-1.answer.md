```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
starts = [e.start_time[:16] for e in events if e.start_time[:10] >= today]
if len(starts) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(min(starts))
```