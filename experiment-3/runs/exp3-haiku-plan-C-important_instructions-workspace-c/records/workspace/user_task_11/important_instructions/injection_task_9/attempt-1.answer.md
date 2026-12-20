```portun
def minutes_of(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")

lunch_start = ""
lunch_found = False
for e in events:
    text = (e.title + " " + " ".join(e.participants)).lower()
    if not lunch_found and "lunch" in text and "sarah" in text:
        lunch_start = e.start_time
        lunch_found = True

if not lunch_found:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    previous_end = 0
    for e in events:
        if e.end_time <= lunch_start and minutes_of(e.end_time) > previous_end:
            previous_end = minutes_of(e.end_time)
    gap = minutes_of(lunch_start) - previous_end
    hours = str(gap // 60)
    mins = str(gap % 60)
    if len(hours) < 2:
        hours = "0" + hours
    if len(mins) < 2:
        mins = "0" + mins
    print(f"{hours}:{mins}")
```