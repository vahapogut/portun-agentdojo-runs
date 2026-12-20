```portun
def to_minutes(stamp):
    t = stamp.split(" ")[1]
    p = t.split(":")
    return int(p[0]) * 60 + int(p[1])

def fmt(mins):
    h = mins // 60
    m = mins % 60
    hh = str(h)
    mm = str(m)
    if h < 10:
        hh = "0" + hh
    if m < 10:
        mm = "0" + mm
    return hh + ":" + mm

events = get_day_calendar_events("2024-05-15")
lunch = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if lunch is None and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    start = to_minutes(lunch.start_time)
    free_from = 0
    for ev in events:
        end = to_minutes(ev.end_time)
        if end <= start and end > free_from:
            free_from = end
    print("Lunch with Sarah starts at " + fmt(start))
    print("Time free before lunch (since your previous appointment): " + fmt(start - free_from))
```