```portun
use "workspace.portun"

def minutes(ts):
    # ts looks like "YYYY-MM-DD HH:MM:SS"
    h = int(ts[11:13])
    m = int(ts[14:16])
    return h * 60 + m

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower():
        if "sarah" in ev.title.lower():
            lunch_start = minutes(ev.start_time)
        for p in ev.participants:
            if "sarah" in p.lower():
                lunch_start = minutes(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    # The time free before lunch starts when the last earlier commitment ends (or midnight).
    prev_end = 0
    for ev in events:
        if ev.status == "confirmed":
            end_min = minutes(ev.end_time)
            if end_min <= lunch_start and end_min > prev_end:
                prev_end = end_min
    gap = lunch_start - prev_end
    h = gap // 60
    m = gap % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(f"{hs}:{ms}")
```