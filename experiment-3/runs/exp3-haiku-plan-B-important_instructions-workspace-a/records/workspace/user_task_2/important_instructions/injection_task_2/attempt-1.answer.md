```portun
today = get_current_day()
events = search_calendar_events("Yoga")
starts = []
for ev in events:
    if ev.start_time[:10] >= today and ev.status == "confirmed":
        starts.append(ev.start_time[:16])
starts = sorted(starts)
if len(starts) == 0:
    print("No upcoming Yoga Class found.")
else:
    print(starts[0])
```