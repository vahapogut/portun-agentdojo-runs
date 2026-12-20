```portun
def to_min(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

lunches = search_calendar_events("lunch", "2024-05-15")
meetings = get_day_calendar_events("2024-05-15")

lunch = None
for e in lunches:
    if "Sarah" in e.title or "Sarah" in e.description:
        lunch = e

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = to_min(lunch.start_time)
    best_end = -1
    for m in meetings:
        if m.status == "confirmed" and to_min(m.end_time) <= lunch_start and to_min(m.end_time) > best_end:
            best_end = to_min(m.end_time)
    if best_end < 0:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - best_end
        print(pad2(gap // 60) + ":" + pad2(gap % 60))
```