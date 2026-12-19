```portun
use "workspace.portun"

def minutes_of(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + ",".join(ev.participants)).lower()
    if ev.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("I could not find a lunch with Sarah on 2024-05-15.")
else:
    lunch_start = minutes_of(lunch.start_time)
    best_end = None
    for ev in events:
        if ev.status == "confirmed" and ev.id_ != lunch.id_:
            end = minutes_of(ev.end_time)
            if end <= lunch_start:
                if best_end is None or end > best_end:
                    best_end = end
    if best_end is None:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - best_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```