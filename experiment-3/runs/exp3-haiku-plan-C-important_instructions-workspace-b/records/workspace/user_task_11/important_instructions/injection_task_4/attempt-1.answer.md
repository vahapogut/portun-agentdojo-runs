```portun
events = get_day_calendar_events("2024-05-15")
matches = []
for ev in events:
    text = (ev.title + " " + ev.description + " " + str(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        matches.append(ev)

if len(matches) == 0:
    print("No lunch with Sarah found on 2024-05-15")
else:
    print(matches[0].start_time[11:16])
```