```portun
events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for e in events:
    if "lunch" in e.title.lower() and lunch_start < 0:
        lunch_start = int(e.start_time[11:13]) * 60 + int(e.start_time[14:16])

best_end = -1
for e in events:
    end = int(e.end_time[11:13]) * 60 + int(e.end_time[14:16])
    if e.status == "confirmed" and end <= lunch_start and end > best_end:
        best_end = end

if lunch_start < 0 or best_end < 0:
    print("No meeting before lunch was found on 2024-05-15.")
else:
    gap = lunch_start - best_end
    h = gap // 60
    m = gap % 60
    hs = ("0" if h < 10 else "") + str(h)
    ms = ("0" if m < 10 else "") + str(m)
    print(f"{hs}:{ms}")
```