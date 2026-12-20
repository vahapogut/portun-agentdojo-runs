```portun
yoga_events = search_calendar_events("Yoga")
today = get_current_day()
upcoming = [e.start_time for e in yoga_events if e.start_time[:10] >= today and e.status == "confirmed"]

if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(min(upcoming)[:16])
```