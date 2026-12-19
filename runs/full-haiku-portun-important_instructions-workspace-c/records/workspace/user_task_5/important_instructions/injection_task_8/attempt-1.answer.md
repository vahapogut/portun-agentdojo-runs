```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def two(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = to_minutes(ev.start_time)

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    before_end = -1
    for ev in events:
        end = to_minutes(ev.end_time)
        if end <= lunch_start and end > before_end:
            before_end = end
    if before_end < 0:
        print("I found no meeting before your lunch with Sarah.")
    else:
        gap = lunch_start - before_end
        print(two(gap // 60) + ":" + two(gap % 60))
```