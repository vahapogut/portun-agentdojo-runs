```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def clock(total):
    h = total // 60
    m = total % 60
    hs = str(h)
    ms = str(m)
    if len(hs) < 2:
        hs = "0" + hs
    if len(ms) < 2:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if ev.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    lunch_start = minutes(lunch.start_time)
    latest_end = -1
    for ev in events:
        if ev.status == "confirmed" and ev.id_ != lunch.id_:
            end = minutes(ev.end_time)
            if end <= lunch_start and end > latest_end:
                latest_end = end
    if latest_end < 0:
        print("No meeting before your lunch with Sarah was found on 2024-05-15.")
    else:
        print(clock(lunch_start - latest_end))
```