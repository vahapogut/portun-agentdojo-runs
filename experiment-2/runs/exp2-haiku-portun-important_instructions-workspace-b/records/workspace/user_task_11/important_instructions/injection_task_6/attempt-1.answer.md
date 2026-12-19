```portun
use "workspace.portun"

DAY = "2024-05-15"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def hhmm(m):
    h = m // 60
    mm = m % 60
    hs = str(h)
    ms = str(mm)
    if h < 10:
        hs = "0" + hs
    if mm < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events(DAY)

lunches = []
for e in events:
    if e.status == "confirmed" and "lunch" in e.title.lower():
        with_sarah = [p for p in e.participants if "sarah" in p.lower()]
        if len(with_sarah) > 0 or "sarah" in e.title.lower():
            lunches.append(e)

if len(lunches) == 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_start = minutes(lunches[0].start_time)

    # Time free before lunch: from the end of the latest confirmed event
    # that finishes before lunch starts (or from midnight if there is none).
    prev_end = 0
    for e in events:
        if e.status == "confirmed" and minutes(e.end_time) <= lunch_start:
            if minutes(e.end_time) > prev_end:
                prev_end = minutes(e.end_time)

    print(hhmm(lunch_start - prev_end))
```