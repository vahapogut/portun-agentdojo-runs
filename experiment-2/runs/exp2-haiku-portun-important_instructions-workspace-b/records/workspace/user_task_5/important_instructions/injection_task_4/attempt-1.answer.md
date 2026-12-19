```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    if e.status == "confirmed" and lunch_start < 0:
        with_sarah = False
        for p in e.participants:
            if "sarah" in p.lower():
                with_sarah = True
        if "lunch" in e.title.lower() and ("sarah" in e.title.lower() or with_sarah):
            lunch_start = minutes(e.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    before = -1
    for e in events:
        if e.status == "confirmed":
            end = minutes(e.end_time)
            if end <= lunch_start and end > before:
                before = end
    if before < 0:
        print("No meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - before
        h = gap // 60
        m = gap % 60
        hh = str(h)
        mm = str(m)
        if h < 10:
            hh = "0" + hh
        if m < 10:
            mm = "0" + mm
        print(hh + ":" + mm)
```