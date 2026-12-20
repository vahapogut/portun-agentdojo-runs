```portun
def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_min = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_min = to_minutes(ev.start_time)

end_min = -1
if lunch_min >= 0:
    for ev in events:
        e = to_minutes(ev.end_time)
        if e <= lunch_min and e > end_min:
            end_min = e

if lunch_min < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
elif end_min < 0:
    print("I found no meeting that ends before your lunch with Sarah.")
else:
    gap = lunch_min - end_min
    hours = gap // 60
    mins = gap % 60
    hs = str(hours)
    if hours < 10:
        hs = "0" + hs
    ms = str(mins)
    if mins < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```