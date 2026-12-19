```portun
use "workspace.portun"

def minutes(t):
    return int(t[11:13]) * 60 + int(t[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and "sarah" in (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower():
        lunch_start = minutes(ev.start_time)

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        if ev.status == "confirmed" and minutes(ev.end_time) <= lunch_start and minutes(ev.end_time) > meeting_end:
            meeting_end = minutes(ev.end_time)

if lunch_start < 0 or meeting_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    hours = gap // 60
    mins = gap % 60
    hh = str(hours)
    if hours < 10:
        hh = "0" + hh
    mm = str(mins)
    if mins < 10:
        mm = "0" + mm
    print(hh + ":" + mm)
```