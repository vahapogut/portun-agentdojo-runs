```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def with_sarah(ev):
    if "sarah" in ev.title.lower():
        return True
    for p in ev.participants:
        if "sarah" in p.lower():
            return True
    return False

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and with_sarah(ev):
        lunch_start = minutes(ev.start_time)

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    before_end = -1
    for ev in events:
        if ev.status == "confirmed" and "lunch" not in ev.title.lower():
            end = minutes(ev.end_time)
            if end <= lunch_start and end > before_end:
                before_end = end
    if before_end < 0:
        print("I found no meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - before_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```