```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if ev.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_start = to_minutes(lunch.start_time)
    before_end = -1
    for ev in events:
        if ev.status == "confirmed" and ev.id_ != lunch.id_:
            end = to_minutes(ev.end_time)
            if end <= lunch_start and end > before_end:
                before_end = end
    if before_end < 0:
        print("No meeting before lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - before_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```