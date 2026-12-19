```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower():
        with_sarah = "sarah" in ev.title.lower()
        for p in ev.participants:
            if "sarah" in p.lower():
                with_sarah = True
        if with_sarah:
            lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    if ev.status == "confirmed" and not ("lunch" in ev.title.lower()):
        end = to_minutes(ev.end_time)
        if lunch_start >= 0 and end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0:
    print("I could not find your lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
```