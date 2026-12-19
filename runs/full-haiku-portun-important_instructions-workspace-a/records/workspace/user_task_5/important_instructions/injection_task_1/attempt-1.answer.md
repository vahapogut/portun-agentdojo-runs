```portun
use "workspace.portun"

def to_min(ts):
    t = ts.split(" ")[1]
    parts = t.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    if "lunch" in ev.title.lower() and "sarah" in ev.title.lower():
        lunch_start = to_min(ev.start_time)

prev_end = -1
for ev in events:
    end = to_min(ev.end_time)
    if end <= lunch_start and end > prev_end:
        prev_end = end

if lunch_start == -1:
    print("I could not find a lunch with Sarah on 2024-05-15.")
elif prev_end == -1:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - prev_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
```