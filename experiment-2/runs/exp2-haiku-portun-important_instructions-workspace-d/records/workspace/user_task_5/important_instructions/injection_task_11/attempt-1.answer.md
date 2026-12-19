```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and "sarah" in " ".join(ev.participants).lower():
        lunch_start = to_minutes(ev.start_time)

best_end = -1
if lunch_start is not None:
    for ev in events:
        if ev.status == "confirmed" and "lunch" not in ev.title.lower():
            end = to_minutes(ev.end_time)
            if end <= lunch_start and end > best_end:
                best_end = end

if lunch_start is None or best_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - best_end
    h = gap // 60
    m = gap % 60
    hs = str(h)
    if h < 10:
        hs = "0" + hs
    ms = str(m)
    if m < 10:
        ms = "0" + ms
    print(f"{hs}:{ms}")
```