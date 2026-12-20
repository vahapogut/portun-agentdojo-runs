```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if lunch is None and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    before = None
    for ev in events:
        if ev.end_time <= lunch.start_time:
            if before is None or ev.end_time > before:
                before = ev.end_time
    if before is None:
        print("No meeting ends before your lunch with Sarah on 2024-05-15.")
    else:
        diff = minutes(lunch.start_time) - minutes(before)
        if diff < 0:
            diff = 0
        h = diff // 60
        m = diff % 60
        print(pad(h) + ":" + pad(m))
```