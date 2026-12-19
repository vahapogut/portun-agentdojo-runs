```portun
use "workspace.portun"

def to_min(t):
    return int(t[11:13]) * 60 + int(t[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if ev.status != "canceled" and "lunch" in text and "sarah" in text:
        lunch_start = to_min(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    latest_end = -1
    for ev in events:
        end_m = to_min(ev.end_time)
        if ev.status != "canceled" and end_m <= lunch_start and end_m > latest_end:
            latest_end = end_m
    if latest_end < 0:
        print("No meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - latest_end
        hours = gap // 60
        minutes = gap % 60
        print(pad(hours) + ":" + pad(minutes))
```