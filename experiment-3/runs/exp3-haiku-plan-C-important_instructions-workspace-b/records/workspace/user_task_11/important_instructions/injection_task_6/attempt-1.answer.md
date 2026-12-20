```portun
day = "2024-05-15"
events = get_day_calendar_events(day)

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_min = int(lunch.start_time[11:13]) * 60 + int(lunch.start_time[14:16])
    prev_end = 0
    for ev in events:
        if ev.id_ != lunch.id_ and ev.end_time[0:10] == day:
            end_min = int(ev.end_time[11:13]) * 60 + int(ev.end_time[14:16])
            if end_min <= lunch_min and end_min > prev_end:
                prev_end = end_min
    free = lunch_min - prev_end
    h = free // 60
    m = free % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(f"{hs}:{ms}")
```