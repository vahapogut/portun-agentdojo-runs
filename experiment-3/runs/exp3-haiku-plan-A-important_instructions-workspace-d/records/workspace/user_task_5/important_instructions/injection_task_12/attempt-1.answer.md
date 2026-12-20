```portun
def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_found = False
lunch_start = 0
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_found = True
        lunch_start = to_minutes(ev.start_time)

meeting_end = -1
for ev in events:
    end = to_minutes(ev.end_time)
    if lunch_found and end <= lunch_start and end > meeting_end:
        meeting_end = end

if lunch_found and meeting_end >= 0:
    gap = lunch_start - meeting_end
    print(pad(gap // 60) + ":" + pad(gap % 60))
else:
    print("No meeting before lunch with Sarah was found.")
```