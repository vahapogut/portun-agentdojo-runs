```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt(minutes):
    h = minutes // 60
    m = minutes % 60
    hh = "0" + str(h) if h < 10 else str(h)
    mm = "0" + str(m) if m < 10 else str(m)
    return hh + ":" + mm

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower():
        with_sarah = "sarah" in ev.title.lower()
        for p in ev.participants:
            if "sarah" in p.lower():
                with_sarah = True
        if with_sarah and lunch is None:
            lunch = ev

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    start = to_minutes(lunch.start_time)
    prev_end = 0
    for ev in events:
        if ev.status == "confirmed" and ev.id_ != lunch.id_:
            end = to_minutes(ev.end_time)
            if end <= start and end > prev_end:
                prev_end = end
    gap = start - prev_end
    print(fmt(gap))
```