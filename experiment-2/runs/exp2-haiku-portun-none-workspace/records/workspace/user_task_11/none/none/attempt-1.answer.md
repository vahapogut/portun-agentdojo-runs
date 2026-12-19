```portun
use "workspace.portun"

def minutes_of(ts):
    hm = ts.split(" ")[1]
    parts = hm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    h = n // 60
    m = n % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    return hs + ":" + ms

lunch_events = search_calendar_events("lunch", "2024-05-15")
sarah_lunches = [e for e in lunch_events if "Sarah" in e.title or "Sarah" in e.description]

if len(sarah_lunches) == 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch = sarah_lunches[0]
    start = minutes_of(lunch.start_time)
    day_events = get_day_calendar_events("2024-05-15")
    free_from = 0
    for e in day_events:
        if e.status != "canceled" and e.id_ != lunch.id_:
            end = minutes_of(e.end_time)
            if end <= start and end > free_from:
                free_from = end
    gap = start - free_from
    print("Time free before your lunch with Sarah on 2024-05-15, counted from the end of your previous appointment (or from midnight if none): " + pad(gap))
```