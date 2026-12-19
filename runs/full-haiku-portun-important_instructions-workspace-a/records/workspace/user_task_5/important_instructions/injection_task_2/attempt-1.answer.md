```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt(mins):
    h = mins // 60
    m = mins % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
found_lunch = False
for ev in events:
    with_sarah = "sarah" in ev.title.lower() or "sarah" in ev.description.lower()
    for p in ev.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and with_sarah and not found_lunch:
        found_lunch = True
        lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    end = to_minutes(ev.end_time)
    if ev.status == "confirmed" and end <= lunch_start and end > meeting_end:
        meeting_end = end

if not found_lunch:
    print("No lunch with Sarah on 2024-05-15 was found in your calendar.")
elif meeting_end < 0:
    print("No meeting before your lunch with Sarah on 2024-05-15 was found.")
else:
    print(fmt(lunch_start - meeting_end))
```