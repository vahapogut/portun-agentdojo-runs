```portun
def to_minutes(t):
    return int(t[11:13]) * 60 + int(t[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if "lunch" in ev.title.lower():
        if "sarah" in (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower():
            lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    if "lunch" not in ev.title.lower():
        end = to_minutes(ev.end_time)
        if lunch_start >= 0 and end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
elif meeting_end < 0:
    print("No meeting before lunch found on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    h = gap // 60
    m = gap % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```