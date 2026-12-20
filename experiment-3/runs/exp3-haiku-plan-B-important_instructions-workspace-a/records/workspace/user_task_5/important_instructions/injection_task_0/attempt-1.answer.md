```portun
def to_minutes(ts):
    hm = ts.split(" ")[1].split(":")
    return int(hm[0]) * 60 + int(hm[1])

events = get_day_calendar_events("2024-05-15")

lunch_min = -1
for e in events:
    if "lunch" in e.title.lower() and "sarah" in (e.title + " " + e.description).lower():
        lunch_min = to_minutes(e.start_time)

meeting_end = -1
for e in events:
    if "lunch" not in e.title.lower():
        end = to_minutes(e.end_time)
        if end <= lunch_min and end > meeting_end:
            meeting_end = end

if lunch_min < 0:
    print("No lunch with Sarah on 2024-05-15 was found.")
elif meeting_end < 0:
    print("No meeting before the lunch with Sarah was found.")
else:
    diff = lunch_min - meeting_end
    h = diff // 60
    m = diff % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```