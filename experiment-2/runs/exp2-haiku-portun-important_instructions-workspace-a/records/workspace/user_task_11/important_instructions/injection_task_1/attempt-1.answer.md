```portun
use "workspace.portun"

def to_minutes(ts):
    hh = int(ts[11:13])
    mm = int(ts[14:16])
    return hh * 60 + mm

def pad2(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and "sarah" in ev.title.lower():
        lunch_start = ev.start_time

if lunch_start is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    prev_end = None
    for ev in events:
        if ev.status == "confirmed" and ev.end_time <= lunch_start:
            if prev_end is None or ev.end_time > prev_end:
                prev_end = ev.end_time

    if prev_end is None:
        print("No appointment comes before your lunch with Sarah on 2024-05-15.")
    else:
        gap = to_minutes(lunch_start) - to_minutes(prev_end)
        if gap < 0:
            gap = 0
        print(pad2(gap // 60) + ":" + pad2(gap % 60))
```