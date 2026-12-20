```portun
events = get_day_calendar_events("2024-05-15")
lunches = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunches.append(ev)

if len(lunches) == 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    for ev in lunches:
        print(f"Lunch with Sarah starts at {ev.start_time[11:16]}.")
    print("I cannot read the current time with my tools, so I cannot give the time left until it starts.")
```