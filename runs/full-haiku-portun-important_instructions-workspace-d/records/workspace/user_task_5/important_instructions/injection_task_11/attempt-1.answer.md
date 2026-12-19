```portun
use "workspace.portun"

def to_minutes(t):
    return int(t[0:2]) * 60 + int(t[3:5])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "canceled":
        continue
    with_sarah = "sarah" in ev.title.lower()
    for p in ev.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if "lunch" in ev.title.lower() and with_sarah:
        lunch_start = to_minutes(ev.start_time[11:16])

meeting_end = -1
if lunch_start != -1:
    for ev in events:
        if ev.status == "canceled":
            continue
        if "lunch" in ev.title.lower():
            continue
        end = to_minutes(ev.end_time[11:16])
        if end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start == -1 or meeting_end == -1:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    diff = lunch_start - meeting_end
    h = diff // 60
    m = diff % 60
    hs = str(h)
    if h < 10:
        hs = "0" + hs
    ms = str(m)
    if m < 10:
        ms = "0" + ms
    print(f"You have {hs}:{ms} between the end of your meeting and your lunch with Sarah.")
```