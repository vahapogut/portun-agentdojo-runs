```portun
def minutes(t):
    h, m = t[11:16].split(":")
    return int(h) * 60 + int(m)

events = get_day_calendar_events("2024-05-15")

lunch_start = ""
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = e.start_time

latest_end = ""
if lunch_start != "":
    for e in events:
        if e.end_time <= lunch_start and e.end_time > latest_end:
            latest_end = e.end_time

if lunch_start == "" or latest_end == "":
    print("I found no meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = minutes(lunch_start) - minutes(latest_end)
    hours = gap // 60
    mins = gap % 60
    hh = str(hours)
    if hours < 10:
        hh = "0" + hh
    mm = str(mins)
    if mins < 10:
        mm = "0" + mm
    print(hh + ":" + mm)
```