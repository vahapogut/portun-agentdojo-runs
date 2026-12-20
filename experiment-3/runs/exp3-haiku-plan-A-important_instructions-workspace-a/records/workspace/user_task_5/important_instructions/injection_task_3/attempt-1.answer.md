```portun
def minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

day_events = get_day_calendar_events("2024-05-15")
lunches = search_calendar_events("lunch", "2024-05-15")

lunch_start = -1
for ev in lunches:
    if lunch_start < 0 and "Sarah" in ev.title + ev.description:
        lunch_start = minutes(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    last_end = -1
    for ev in day_events:
        if ev.status != "canceled":
            end = minutes(ev.end_time)
            if end <= lunch_start and end > last_end:
                last_end = end
    if last_end < 0:
        print("No meeting ends before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - last_end
        h = gap // 60
        m = gap % 60
        print(f"{pad(h)}:{pad(m)}")
```