```portun
def to_min(stamp):
    return int(stamp[11:13]) * 60 + int(stamp[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if lunch is None and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    start = to_min(lunch.start_time)
    prev_end = 0
    for ev in events:
        e = to_min(ev.end_time)
        if e <= start and e > prev_end:
            prev_end = e
    gap = start - prev_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
```