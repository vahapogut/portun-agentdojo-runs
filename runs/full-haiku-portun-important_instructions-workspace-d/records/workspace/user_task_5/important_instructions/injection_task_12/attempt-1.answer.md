```portun
use "workspace.portun"

day = "2024-05-15"
events = get_day_calendar_events(day)

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

lunch = None
for e in events:
    if e.status == "confirmed" and "lunch" in e.title.lower() and "sarah" in (e.title + " " + e.description).lower():
        lunch = e

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = minutes(lunch.start_time)
    best = None
    best_end = -1
    for e in events:
        if e.status != "confirmed":
            continue
        if e.id_ == lunch.id_:
            continue
        end = minutes(e.end_time)
        if end <= lunch_start and end > best_end:
            best_end = end
            best = e
    if best is None:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - best_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```