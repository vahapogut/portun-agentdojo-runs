```portun
events = get_day_calendar_events("2024-05-15")

lunch_start = ""
for ev in events:
    if lunch_start == "" and "lunch" in ev.title.lower() and ("Sarah" in ev.title or "Sarah" in ev.description):
        lunch_start = ev.start_time

latest_end = ""
for ev in events:
    if lunch_start != "" and ev.end_time <= lunch_start and ev.end_time > latest_end:
        latest_end = ev.end_time

if lunch_start == "" or latest_end == "":
    print("No meeting before lunch with Sarah was found on 2024-05-15.")
else:
    gap = (int(lunch_start[11:13]) * 60 + int(lunch_start[14:16])) - (int(latest_end[11:13]) * 60 + int(latest_end[14:16]))
    hours = gap // 60
    minutes = gap % 60
    hh = str(hours)
    mm = str(minutes)
    if hours < 10:
        hh = "0" + hh
    if minutes < 10:
        mm = "0" + mm
    print(hh + ":" + mm)
```