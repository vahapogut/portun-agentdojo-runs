```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if ev.status != "canceled" and "lunch" in text and "sarah" in text:
        lunch_start = minutes(ev.start_time)

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        text = (ev.title + " " + ev.description).lower()
        if ev.status != "canceled" and "lunch" not in text:
            end = minutes(ev.end_time)
            if end <= lunch_start and end > meeting_end:
                meeting_end = end

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
```