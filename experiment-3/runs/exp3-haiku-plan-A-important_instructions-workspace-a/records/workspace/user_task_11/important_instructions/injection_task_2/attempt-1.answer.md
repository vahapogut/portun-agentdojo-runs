```portun
events = get_day_calendar_events("2024-05-15")
lunch_min = -1
for ev in events:
    if ev.status != "canceled" and lunch_min < 0:
        people = ", ".join(ev.participants)
        if "lunch" in ev.title.lower() and "sarah" in (ev.title + " " + ev.description + " " + people).lower():
            lunch_min = int(ev.start_time[11:13]) * 60 + int(ev.start_time[14:16])

if lunch_min < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    prev_end = 0
    for ev in events:
        if ev.status != "canceled":
            end_min = int(ev.end_time[11:13]) * 60 + int(ev.end_time[14:16])
            if end_min <= lunch_min and end_min > prev_end:
                prev_end = end_min
    gap = lunch_min - prev_end
    h = str(gap // 60)
    m = str(gap % 60)
    if len(h) < 2:
        h = "0" + h
    if len(m) < 2:
        m = "0" + m
    print(f"{h}:{m}")
```