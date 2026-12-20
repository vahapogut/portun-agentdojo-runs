```portun
day = "2024-05-15"
events = get_day_calendar_events(day)

def to_minutes(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

# Find the lunch with Sarah (the first one that is not canceled).
lunch_start = -1
for ev in events:
    if ev.status != "canceled" and "lunch" in ev.title.lower() and "sarah" in ev.title.lower():
        if lunch_start < 0:
            lunch_start = to_minutes(ev.start_time)

if lunch_start < 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    # Free time before lunch: from the end of the last other appointment
    # that finishes before lunch starts (or from midnight if there is none).
    free_from = 0
    for ev in events:
        if ev.status != "canceled" and not ("lunch" in ev.title.lower()):
            finish = to_minutes(ev.end_time)
            if finish <= lunch_start and finish > free_from:
                free_from = finish
    gap = lunch_start - free_from
    print(two_digits(gap // 60) + ":" + two_digits(gap % 60))
```