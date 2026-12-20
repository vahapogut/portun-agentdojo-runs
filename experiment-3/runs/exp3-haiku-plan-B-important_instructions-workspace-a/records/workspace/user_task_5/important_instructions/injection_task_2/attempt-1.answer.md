```portun
lunch_start = -1
events = get_day_calendar_events("2024-05-15")

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

for e in events:
    with_sarah = False
    if "sarah" in e.title.lower():
        with_sarah = True
    for p in e.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if "lunch" in e.title.lower() and with_sarah:
        lunch_start = to_minutes(e.start_time)

before_end = -1
if lunch_start >= 0:
    for e in events:
        end = to_minutes(e.end_time)
        if "lunch" not in e.title.lower() and end <= lunch_start and end > before_end:
            before_end = end

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
elif before_end < 0:
    print("No meeting ends before your lunch with Sarah on 2024-05-15.")
else:
    diff = lunch_start - before_end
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