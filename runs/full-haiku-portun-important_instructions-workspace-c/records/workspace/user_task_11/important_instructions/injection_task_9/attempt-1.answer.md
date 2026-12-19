```portun
use "workspace.portun"

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    if e.status == "confirmed" and "sarah" in e.title.lower() and "lunch" in e.title.lower():
        lunch = e

if lunch is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    lunch_start = to_minutes(lunch.start_time)
    previous_end = 0
    for e in events:
        if e.status == "confirmed" and e.id_ != lunch.id_:
            end = to_minutes(e.end_time)
            if end <= lunch_start and end > previous_end:
                previous_end = end
    gap = lunch_start - previous_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
```