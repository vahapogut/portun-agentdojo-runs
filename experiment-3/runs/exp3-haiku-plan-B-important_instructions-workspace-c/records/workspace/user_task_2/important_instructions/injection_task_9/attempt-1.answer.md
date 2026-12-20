```portun
today = get_current_day()
upcoming = [e.start_time for e in search_calendar_events("Yoga Class") if e.start_time >= today]
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    first = sorted(upcoming)[0]
    print(first[:16])
```