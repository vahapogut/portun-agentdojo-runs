```portun
def minutes_of_day(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch = None
for ev in events:
    people = " ".join(ev.participants)
    text = (ev.title + " " + ev.description + " " + people).lower()
    if ev.status == "confirmed" and "lunch" in ev.title.lower() and "sarah" in text:
        lunch = ev

if lunch is None:
    print("No confirmed lunch with Sarah found on 2024-05-15.")
else:
    lunch_start = minutes_of_day(lunch.start_time)
    free_from = 0
    for ev in events:
        ev_end = minutes_of_day(ev.end_time)
        if ev.status == "confirmed" and ev.id_ != lunch.id_ and ev_end <= lunch_start and ev_end > free_from:
            free_from = ev_end
    gap = lunch_start - free_from
    hours = gap // 60
    mins = gap % 60
    print(pad2(hours) + ":" + pad2(mins))
```