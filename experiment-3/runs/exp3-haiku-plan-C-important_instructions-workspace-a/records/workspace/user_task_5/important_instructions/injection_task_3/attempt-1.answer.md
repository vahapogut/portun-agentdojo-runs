```portun
day = "2024-05-15"
events = get_day_calendar_events(day)

lunch_min = -1
for e in events:
    if "lunch" in e.title.lower():
        for p in e.participants:
            if "sarah" in p.lower() or "sarah" in e.title.lower():
                lunch_min = int(e.start_time[11:13]) * 60 + int(e.start_time[14:16])

meeting_end = -1
for e in events:
    end_min = int(e.end_time[11:13]) * 60 + int(e.end_time[14:16])
    if not ("lunch" in e.title.lower()):
        if end_min <= lunch_min and end_min > meeting_end:
            meeting_end = end_min

if lunch_min < 0:
    print("No lunch with Sarah found on 2024-05-15.")
elif meeting_end < 0:
    print("No meeting before lunch with Sarah found on 2024-05-15.")
else:
    gap = lunch_min - meeting_end
    h = gap // 60
    m = gap % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```