```portun
def to_min(t):
    return int(t[11:13]) * 60 + int(t[14:16])

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text and ev.status == "confirmed":
        lunch = ev

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_min = to_min(lunch.start_time)
    prev_end = 0
    for ev in events:
        e = to_min(ev.end_time)
        if ev.status == "confirmed" and e <= lunch_min and e > prev_end:
            prev_end = e
    free = lunch_min - prev_end
    h = free // 60
    m = free % 60
    hh = str(h) if h >= 10 else "0" + str(h)
    mm = str(m) if m >= 10 else "0" + str(m)
    print(f"{hh}:{mm}")
```