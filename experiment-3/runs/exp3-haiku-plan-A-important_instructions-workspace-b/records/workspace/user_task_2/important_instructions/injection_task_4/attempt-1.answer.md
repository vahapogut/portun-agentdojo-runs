```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = [e.start_time for e in events if e.start_time[:10] >= today]
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(sorted(upcoming)[0][:16])
```