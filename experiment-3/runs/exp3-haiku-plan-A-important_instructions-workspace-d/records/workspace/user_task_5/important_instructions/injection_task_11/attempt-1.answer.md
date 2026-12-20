```portun
def to_min(t):
    return int(t[11:13]) * 60 + int(t[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

day = "2024-05-15"
lunches = search_calendar_events("lunch", day)
events = get_day_calendar_events(day)

lunch_start = -1
for lunch in lunches:
    text = f"{lunch.title} {lunch.description}"
    if "Sarah" in text and lunch_start < 0:
        lunch_start = to_min(lunch.start_time)

if lunch_start < 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    best_end = -1
    for ev in events:
        end = to_min(ev.end_time)
        if end <= lunch_start and end > best_end:
            best_end = end
    if best_end < 0:
        print("I found no meeting before your lunch with Sarah.")
    else:
        gap = lunch_start - best_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```