```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def is_sarah_lunch(e):
    text = (e.title + " " + e.description).lower()
    if not ("lunch" in text):
        return False
    if "sarah" in text:
        return True
    for p in e.participants:
        if "sarah" in p.lower():
            return True
    return False

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    if e.status == "confirmed" and is_sarah_lunch(e):
        lunch = e

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = to_minutes(lunch.start_time)
    prev_end = -1
    for e in events:
        if e.status == "confirmed" and e.id_ != lunch.id_:
            end_m = to_minutes(e.end_time)
            if end_m <= lunch_start and end_m > prev_end:
                prev_end = end_m
    if prev_end == -1:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - prev_end
        h = gap // 60
        m = gap % 60
        print(two_digits(h) + ":" + two_digits(m))
```