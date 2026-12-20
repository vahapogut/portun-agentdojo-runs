```portun
def minutes(ts):
    clock = ts.split(" ")[1]
    parts = clock.split(":")
    return int(parts[0]) * 60 + int(parts[1])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    text = (e.title + " " + e.description + " " + " ".join(e.participants)).lower()
    if lunch_start < 0 and "lunch" in text and "sarah" in text:
        lunch_start = minutes(e.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    free_from = 0
    for e in events:
        end_m = minutes(e.end_time)
        if end_m <= lunch_start and end_m > free_from:
            free_from = end_m
    gap = lunch_start - free_from
    h = gap // 60
    m = gap % 60
    hs = str(h)
    if h < 10:
        hs = "0" + hs
    ms = str(m)
    if m < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```