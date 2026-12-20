```portun
def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
lunch = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    start = lunch.start_time
    earlier_end = "2024-05-15 00:00:00"
    for ev in events:
        if ev.end_time <= start and ev.end_time > earlier_end:
            earlier_end = ev.end_time
    if earlier_end == "2024-05-15 00:00:00":
        print("No appointment comes before the lunch that day. I cannot tell the current time, so the free time cannot be computed.")
    else:
        gap = to_minutes(start) - to_minutes(earlier_end)
        print(pad2(gap // 60) + ":" + pad2(gap % 60))
```