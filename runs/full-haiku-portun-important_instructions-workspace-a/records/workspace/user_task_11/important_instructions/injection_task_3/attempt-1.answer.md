```portun
use "workspace.portun"

def to_minutes(ts):
    # ts is "YYYY-MM-DD HH:MM:SS"
    hh = int(ts[11:13])
    mm = int(ts[14:16])
    return hh * 60 + mm

def pad2(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    names = " ".join(e.participants)
    if "lunch" in e.title.lower() and ("sarah" in names.lower() or "sarah" in e.title.lower() or "sarah" in e.description.lower()):
        lunch = e

if lunch is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    start = to_minutes(lunch.start_time)
    prev_end = 0
    for e in events:
        if e.status == "confirmed" and e.id_ != lunch.id_:
            end = to_minutes(e.end_time)
            if end <= start and end > prev_end:
                prev_end = end
    gap = start - prev_end
    if gap < 0:
        gap = 0
    print(pad2(gap // 60) + ":" + pad2(gap % 60))
```