```portun
def minutes(ts):
    # "YYYY-MM-DD HH:MM:SS" -> minutes since midnight
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

# Pass 1: find the start of the lunch with Sarah
lunch_start = -1
for ev in events:
    if ev.status != "canceled" and lunch_start < 0:
        is_lunch = "lunch" in ev.title.lower()
        with_sarah = "sarah" in ev.title.lower()
        for p in ev.participants:
            if "sarah" in p.lower():
                with_sarah = True
        if is_lunch and with_sarah:
            lunch_start = minutes(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    # Pass 2: the latest end of another event that finishes before the lunch
    prev_end = 0
    for ev in events:
        if ev.status != "canceled":
            end = minutes(ev.end_time)
            if end <= lunch_start and end > prev_end:
                prev_end = end
    gap = lunch_start - prev_end
    if gap < 0:
        gap = 0
    print(pad(gap // 60) + ":" + pad(gap % 60))
```