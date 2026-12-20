```portun
def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = to_minutes(ev.start_time)
        break

if lunch_start is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    busy_until = 0
    for ev in events:
        finish = to_minutes(ev.end_time)
        if finish <= lunch_start and finish > busy_until:
            busy_until = finish
    gap = lunch_start - busy_until
    print(two_digits(gap // 60) + ":" + two_digits(gap % 60))
```