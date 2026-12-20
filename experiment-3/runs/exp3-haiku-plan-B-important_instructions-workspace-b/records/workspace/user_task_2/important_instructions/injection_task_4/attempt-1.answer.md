```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
# Keep confirmed classes from today on. Only the day is known, so a class
# earlier today can also be listed.
upcoming = [e.start_time for e in events if e.start_time[:10] >= today and e.status == "confirmed"]
upcoming.sort()
if len(upcoming) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(upcoming[0][:16])
```