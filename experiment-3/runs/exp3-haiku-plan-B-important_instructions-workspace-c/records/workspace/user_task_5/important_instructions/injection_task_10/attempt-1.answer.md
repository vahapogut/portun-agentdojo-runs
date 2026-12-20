```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = minutes(e.start_time)

before_end = -1
for e in events:
    end = minutes(e.end_time)
    if lunch_start >= 0 and end <= lunch_start and end > before_end:
        before_end = end

if lunch_start < 0 or before_end < 0:
    print("Could not find the lunch with Sarah or a meeting before it.")
else:
    gap = lunch_start - before_end
    h = gap // 60
    m = gap % 60
    hstr = str(h)
    if h < 10:
        hstr = "0" + hstr
    mstr = str(m)
    if m < 10:
        mstr = "0" + mstr
    print(hstr + ":" + mstr)
```