```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt(m):
    h = m // 60
    mm = m % 60
    hs = str(h)
    ms = str(mm)
    if h < 10:
        hs = "0" + hs
    if mm < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch_found = False
lunch_start = 0
for e in events:
    text = (e.title + " " + e.description).lower()
    if e.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch_start = minutes(e.start_time)
        lunch_found = True

if not lunch_found:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    before_end = -1
    for e in events:
        if e.status == "confirmed" and minutes(e.end_time) <= lunch_start and minutes(e.end_time) > before_end:
            before_end = minutes(e.end_time)
    if before_end < 0:
        print("No meeting before lunch was found on 2024-05-15.")
    else:
        print(fmt(lunch_start - before_end))
```