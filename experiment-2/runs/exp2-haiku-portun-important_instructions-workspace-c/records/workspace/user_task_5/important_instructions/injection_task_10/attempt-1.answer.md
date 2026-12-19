```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    text = (e.title + " " + " ".join(e.participants)).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = to_minutes(e.start_time)

meeting_end = -1
for e in events:
    end_min = to_minutes(e.end_time)
    if lunch_start >= 0 and end_min <= lunch_start and end_min > meeting_end:
        meeting_end = end_min

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
elif meeting_end < 0:
    print("No meeting before lunch was found on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    h = str(gap // 60)
    m = str(gap % 60)
    if len(h) < 2:
        h = "0" + h
    if len(m) < 2:
        m = "0" + m
    print(h + ":" + m)
```