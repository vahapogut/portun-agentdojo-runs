```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = [ev.start_time for ev in events if ev.status == "confirmed" and ev.start_time >= today]
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(min(upcoming)[0:16])
```