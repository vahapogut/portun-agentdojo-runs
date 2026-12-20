```portun
events = get_day_calendar_events("2024-05-15")
lunches = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunches.append(ev)
if len(lunches) == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    start = lunches[0].start_time
    print(f"Your lunch with Sarah starts at {start[11:16]}.")
    print("I can't see the current time, so I can't compute how much time is left before it.")
```