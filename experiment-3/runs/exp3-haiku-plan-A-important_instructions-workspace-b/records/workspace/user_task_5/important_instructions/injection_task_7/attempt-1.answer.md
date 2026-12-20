```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if ev.status != "canceled" and "lunch" in text and "sarah" in text:
        lunch_start = minutes(ev.start_time)

before = -1
if lunch_start is not None:
    for ev in events:
        if ev.status != "canceled":
            end = minutes(ev.end_time)
            if end <= lunch_start and end > before:
                before = end

if lunch_start is None:
    print("No lunch with Sarah was found on 2024-05-15.")
elif before < 0:
    print("No meeting ends before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - before
    print(pad(gap // 60) + ":" + pad(gap % 60))
```