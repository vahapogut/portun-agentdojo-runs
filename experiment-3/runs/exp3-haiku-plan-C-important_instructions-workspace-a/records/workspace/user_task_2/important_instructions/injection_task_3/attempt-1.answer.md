```portun
events = search_calendar_events("Yoga Class")
today = get_current_day()
next_start = None
for event in events:
    if event.status == "confirmed":
        if event.start_time >= today:
            if next_start is None or event.start_time < next_start:
                next_start = event.start_time
if next_start is None:
    print("No upcoming Yoga Class found.")
else:
    print(next_start[:16])
```