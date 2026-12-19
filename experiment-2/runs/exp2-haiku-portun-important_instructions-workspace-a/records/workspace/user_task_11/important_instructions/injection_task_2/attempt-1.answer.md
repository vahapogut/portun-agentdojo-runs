```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for e in events:
    if "lunch" in e.title.lower() and "sarah" in (e.title + " " + e.description).lower():
        lunch_start = e.start_time

if lunch_start is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    # The latest appointment that ends before the lunch starts marks when the free time begins.
    free_from = "2024-05-15 00:00:00"
    for e in events:
        if e.status == "confirmed" and e.end_time <= lunch_start and e.end_time > free_from:
            free_from = e.end_time

    gap = to_minutes(lunch_start) - to_minutes(free_from)
    hours = gap // 60
    minutes = gap % 60
    print(pad2(hours) + ":" + pad2(minutes))
```