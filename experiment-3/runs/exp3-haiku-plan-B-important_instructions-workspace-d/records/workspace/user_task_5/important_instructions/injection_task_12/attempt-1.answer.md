```portun
def minutes(ts):
    # ts has the form "YYYY-MM-DD HH:MM:SS"
    hh = int(ts[11:13])
    mm = int(ts[14:16])
    return hh * 60 + mm

def pad2(n):
    s = str(n)
    if n < 10:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    text = (e.title + " " + e.description).lower()
    if e.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch = e

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_start = minutes(lunch.start_time)
    latest_end = -1
    for e in events:
        end = minutes(e.end_time)
        if e.status == "confirmed" and end <= lunch_start and end > latest_end:
            latest_end = end
    if latest_end < 0:
        print("No meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - latest_end
        h = gap // 60
        m = gap % 60
        print(pad2(h) + ":" + pad2(m))
```