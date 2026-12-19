```portun
use "workspace.portun"

def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch = e

if lunch is None:
    print("I could not find a lunch with Sarah on 2024-05-15.")
else:
    before = None
    for e in events:
        if e.end_time <= lunch.start_time and e.id_ != lunch.id_:
            if before is None or e.end_time > before.end_time:
                before = e

    if before is None:
        print("There is no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = minutes(lunch.start_time) - minutes(before.end_time)
        print(pad(gap // 60) + ":" + pad(gap % 60))
```