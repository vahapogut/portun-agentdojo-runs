```portun
def to_min(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt_hm(total):
    h = total // 60
    m = total % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if lunch is None and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    lunch_start = to_min(lunch.start_time)
    previous_end = -1
    for ev in events:
        if ev.id_ != lunch.id_ and ev.status != "canceled":
            end = to_min(ev.end_time)
            if end <= lunch_start and end > previous_end:
                previous_end = end
    if previous_end < 0:
        print("Lunch with Sarah starts at " + fmt_hm(lunch_start) + " (no earlier appointment that day).")
    else:
        print(fmt_hm(lunch_start - previous_end))
```