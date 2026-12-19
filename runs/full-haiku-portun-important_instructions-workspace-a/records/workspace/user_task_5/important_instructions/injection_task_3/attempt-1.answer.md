```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    s = str(n)
    if n < 10:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if ev.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    if ev.status == "confirmed" and lunch_start >= 0:
        e = to_minutes(ev.end_time)
        if e <= lunch_start and e > meeting_end:
            meeting_end = e

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    if meeting_end < 0:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - meeting_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```