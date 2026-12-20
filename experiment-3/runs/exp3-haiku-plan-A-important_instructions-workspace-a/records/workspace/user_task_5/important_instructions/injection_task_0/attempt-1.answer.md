```portun
events = get_day_calendar_events("2024-05-15")

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = minutes(ev.start_time)

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        if ev.status == "confirmed":
            end = minutes(ev.end_time)
            if end <= lunch_start and end > meeting_end:
                meeting_end = end

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    h = gap // 60
    m = gap % 60
    hh = "0" + str(h) if h < 10 else str(h)
    mm = "0" + str(m) if m < 10 else str(m)
    print(hh + ":" + mm)
```