```portun
def to_min(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = to_min(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    meeting_end = -1
    for ev in events:
        end = to_min(ev.end_time)
        if end <= lunch_start and end > meeting_end:
            meeting_end = end
    if meeting_end < 0:
        print("No meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - meeting_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```