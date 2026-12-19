```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt(m):
    h = m // 60
    mm = m % 60
    hs = str(h)
    if h < 10:
        hs = "0" + hs
    ms = str(mm)
    if mm < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    sarah_listed = len([p for p in ev.participants if "sarah" in p.lower()]) > 0
    if "lunch" in text and ("sarah" in text or sarah_listed):
        lunch_start = minutes(ev.start_time)

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        end = minutes(ev.end_time)
        if not ("lunch" in ev.title.lower()) and end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    print(fmt(lunch_start - meeting_end))
```