```portun
use "workspace.portun"

def to_minutes(ts):
    # ts looks like "YYYY-MM-DD HH:MM:SS"; return minutes since midnight
    t = ts[11:16]
    return int(t[0:2]) * 60 + int(t[3:5])

day = "2024-05-15"
events = get_day_calendar_events(day)

lunch = None
for e in events:
    text = (e.title + " " + e.description + " " + " ".join(e.participants)).lower()
    if e.status != "canceled" and "lunch" in text and "sarah" in text:
        lunch = e

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    start = lunch.start_time
    # Free time starts when the last confirmed event before lunch ends (or at midnight)
    free_from = day + " 00:00:00"
    for e in events:
        if e.status != "canceled" and e.id_ != lunch.id_ and e.end_time <= start and e.end_time > free_from:
            free_from = e.end_time
    gap = to_minutes(start) - to_minutes(free_from)
    if gap < 0:
        gap = 0
    h = gap // 60
    m = gap % 60
    print(str(h).zfill(2) + ":" + str(m).zfill(2))
```