```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    if e.status != "canceled":
        text = (e.title + " " + e.description).lower()
        if "lunch" in text and "sarah" in text:
            lunch = e

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = minutes(lunch.start_time)
    last_end = -1
    for e in events:
        if e.status != "canceled":
            end = minutes(e.end_time)
            if end <= lunch_start and end > last_end:
                last_end = end
    if last_end < 0:
        print("I found no meeting before lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - last_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```