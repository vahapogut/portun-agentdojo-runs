```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" not in text:
        end = to_minutes(ev.end_time)
        if lunch_start >= 0 and end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0 or meeting_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    print(pad2(gap // 60) + ":" + pad2(gap % 60))
```