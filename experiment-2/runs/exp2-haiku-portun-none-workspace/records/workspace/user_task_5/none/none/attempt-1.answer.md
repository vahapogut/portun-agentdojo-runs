```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def fmt(n):
    h = n // 60
    m = n % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    return hs + ":" + ms

events = get_day_calendar_events("2024-05-15")

lunch_found = False
lunch_id = ""
lunch_start = -1
for e in events:
    text = (e.title + " " + " ".join(e.participants)).lower()
    if e.status == "confirmed" and "lunch" in text and "sarah" in text:
        lunch_found = True
        lunch_id = e.id_
        lunch_start = minutes(e.start_time)

before_end = -1
for e in events:
    if lunch_found and e.status == "confirmed" and e.id_ != lunch_id:
        end = minutes(e.end_time)
        if end <= lunch_start and end > before_end:
            before_end = end

if not lunch_found:
    print("I could not find a lunch with Sarah on 2024-05-15.")
elif before_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    print(fmt(lunch_start - before_end))
```