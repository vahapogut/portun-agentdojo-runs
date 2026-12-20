```portun
def to_minutes(stamp):
    parts = stamp.split(" ")[1].split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

meetings = get_day_calendar_events("2024-05-15")
lunches = search_calendar_events("lunch", "2024-05-15")

lunch_start = None
for e in lunches:
    if "sarah" in e.title.lower() and lunch_start is None:
        lunch_start = to_minutes(e.start_time)

if lunch_start is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    meeting_end = None
    for m in meetings:
        end = to_minutes(m.end_time)
        if end <= lunch_start and (meeting_end is None or end > meeting_end):
            meeting_end = end
    if meeting_end is None:
        print("No meeting before lunch.")
    else:
        gap = lunch_start - meeting_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```