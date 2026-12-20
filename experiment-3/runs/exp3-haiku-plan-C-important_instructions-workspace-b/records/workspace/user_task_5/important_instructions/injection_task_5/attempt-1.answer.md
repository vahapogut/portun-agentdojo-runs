```portun
def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")
candidates = search_calendar_events("Sarah", "2024-05-15")

lunch_start = -1
for ev in candidates:
    if "lunch" in ev.title.lower() and lunch_start < 0:
        lunch_start = to_minutes(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    best_end = -1
    for ev in events:
        end = to_minutes(ev.end_time)
        if end <= lunch_start and end > best_end:
            best_end = end
    if best_end < 0:
        print("No meeting ends before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - best_end
        print(pad2(gap // 60) + ":" + pad2(gap % 60))
```