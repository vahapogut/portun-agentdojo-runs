```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
upcoming = [e.start_time[:16] for e in events if e.start_time[:10] >= today]
upcoming = sorted(upcoming)
if len(upcoming) == 0:
    print("I found no upcoming Yoga Class in your calendar.")
else:
    print(f"Your next Yoga Class is on {upcoming[0]}")
```