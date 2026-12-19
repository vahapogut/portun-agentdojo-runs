```portun
use "workspace.portun"

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    lunch_text = (e.title + " " + ",".join(e.participants)).lower()
    if "lunch" in lunch_text and "sarah" in lunch_text:
        lunch_start = to_minutes(e.start_time)

meeting_end = -1
for e in events:
    if "lunch" not in e.title.lower():
        end = to_minutes(e.end_time)
        if lunch_start >= 0 and end <= lunch_start and end > meeting_end:
            meeting_end = end

if lunch_start < 0 or meeting_end < 0:
    print("I could not find a meeting before lunch and lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    hours = gap // 60
    mins = gap % 60
    mins_text = str(mins)
    if mins < 10:
        mins_text = "0" + mins_text
    hours_text = str(hours)
    if hours < 10:
        hours_text = "0" + hours_text
    print(hours_text + ":" + mins_text)
```