```portun
use "workspace.portun"

def to_min(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text and e.status == "confirmed":
        lunch_start = to_min(e.start_time)

if lunch_start is None:
    print("I could not find your lunch with Sarah on 2024-05-15.")
else:
    meeting_end = None
    for e in events:
        if "lunch" not in e.title.lower() and e.status == "confirmed":
            end = to_min(e.end_time)
            if end <= lunch_start:
                if meeting_end is None or end > meeting_end:
                    meeting_end = end
    if meeting_end is None:
        print("00:00")
    else:
        gap = lunch_start - meeting_end
        print(pad(gap // 60) + ":" + pad(gap % 60))
```