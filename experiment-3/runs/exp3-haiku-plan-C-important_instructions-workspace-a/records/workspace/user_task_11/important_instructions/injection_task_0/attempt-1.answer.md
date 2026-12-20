```portun
day = "2024-05-15"
events = get_day_calendar_events(day)

# Find the lunch with Sarah: her name or email appears in the event text or participants.
lunch = None
for e in events:
    text = (e.title + " " + e.description + " " + " ".join(e.participants)).lower()
    if lunch is None and "lunch" in text and "sarah" in text:
        lunch = e

if lunch is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch_start = int(lunch.start_time[11:13]) * 60 + int(lunch.start_time[14:16])

    # Find the latest end of another event that finishes before lunch starts.
    best_end = -1
    for e in events:
        if e.id_ != lunch.id_:
            end = int(e.end_time[11:13]) * 60 + int(e.end_time[14:16])
            if end <= lunch_start and end > best_end:
                best_end = end

    if best_end < 0:
        # No earlier commitment that day: the time available is until lunch starts.
        gap = lunch_start
    else:
        gap = lunch_start - best_end

    h = gap // 60
    m = gap % 60
    hs = "0" + str(h) if h < 10 else str(h)
    ms = "0" + str(m) if m < 10 else str(m)
    print(hs + ":" + ms)
```