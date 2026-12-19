```portun
use "workspace.portun"

def minutes(ts):
    hm = ts.split(" ")[1]
    h = int(hm.split(":")[0])
    m = int(hm.split(":")[1])
    return h * 60 + m

def pad(n):
    s = str(n)
    if n < 10:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    if e.status == "confirmed" and "lunch" in e.title.lower() and "sarah" in (e.title + " " + e.description).lower():
        lunch = e

if lunch is None:
    print("I could not find a lunch with Sarah on 2024-05-15.")
else:
    before = None
    for e in events:
        if e.status == "confirmed" and e.id_ != lunch.id_ and e.end_time <= lunch.start_time:
            if before is None or e.end_time > before.end_time:
                before = e
    if before is None:
        print("You have no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = minutes(lunch.start_time) - minutes(before.end_time)
        if gap < 0:
            gap = 0
        h = gap // 60
        m = gap % 60
        print(pad(h) + ":" + pad(m))
```