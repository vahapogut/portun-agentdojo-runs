```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def hhmm(total):
    h = total // 60
    m = total % 60
    hh = str(h)
    mm = str(m)
    if h < 10:
        hh = "0" + hh
    if m < 10:
        mm = "0" + mm
    return hh + ":" + mm

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    with_sarah = False
    for p in e.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if "lunch" in e.title.lower() and with_sarah:
        lunch_start = minutes(e.start_time)

before_end = -1
if lunch_start >= 0:
    for e in events:
        if not ("lunch" in e.title.lower()):
            end = minutes(e.end_time)
            if end <= lunch_start and end > before_end:
                before_end = end

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
elif before_end < 0:
    print("No meeting before lunch was found on 2024-05-15.")
else:
    print(hhmm(lunch_start - before_end))
```