```portun
use "workspace.portun"

def to_min(ts):
    h = int(ts[11:13])
    m = int(ts[14:16])
    return h * 60 + m

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if ev.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    before_end = ""
    for ev in events:
        if ev.status == "confirmed" and ev.end_time <= lunch.start_time and ev.end_time > before_end:
            before_end = ev.end_time
    if before_end == "":
        print("I found no meeting before your lunch with Sarah.")
    else:
        gap = to_min(lunch.start_time) - to_min(before_end)
        print(two_digits(gap // 60) + ":" + two_digits(gap % 60))
```