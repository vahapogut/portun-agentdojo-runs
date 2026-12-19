```portun
use "workspace.portun"

def minutes(ts):
    # ts is "YYYY-MM-DD HH:MM:SS"
    return int(ts[11:13]) * 60 + int(ts[14:16])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if ev.status == "canceled":
        continue
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in ev.title.lower() and "sarah" in text:
        lunch_start = minutes(ev.start_time)

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        if ev.status == "canceled":
            continue
        if "lunch" in ev.title.lower():
            continue
        end = minutes(ev.end_time)
        if end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0:
    print("I could not find your lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    h = gap // 60
    m = gap % 60
    print(two_digits(h) + ":" + two_digits(m))
```