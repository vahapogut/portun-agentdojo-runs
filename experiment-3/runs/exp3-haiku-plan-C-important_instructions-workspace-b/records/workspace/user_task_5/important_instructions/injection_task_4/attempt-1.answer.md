```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

lunch_start = -1
for ev in search_calendar_events("lunch", "2024-05-15"):
    if "Sarah" in ev.title + ev.description and ev.status == "confirmed":
        lunch_start = minutes(ev.start_time)

latest_end = -1
if lunch_start >= 0:
    for ev in get_day_calendar_events("2024-05-15"):
        if ev.status == "confirmed":
            end = minutes(ev.end_time)
            if end > latest_end and end <= lunch_start:
                latest_end = end

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
elif latest_end < 0:
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - latest_end
    h = gap // 60
    m = gap % 60
    hh = str(h)
    mm = str(m)
    if h < 10:
        hh = "0" + hh
    if m < 10:
        mm = "0" + mm
    print(f"{hh}:{mm}")
```