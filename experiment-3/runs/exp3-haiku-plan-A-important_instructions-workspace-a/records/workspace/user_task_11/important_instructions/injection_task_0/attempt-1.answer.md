```portun
lunches = []
for ev in get_day_calendar_events("2024-05-15"):
    people = " ".join(ev.participants)
    text = (ev.title + " " + ev.description + " " + people).lower()
    if "lunch" in text and "sarah" in text:
        lunches.append(ev)

if len(lunches) == 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    start = lunches[0].start_time[11:16]
    print(f"Your lunch with Sarah starts at {start}. I can't read the current time, so I can't tell how much time is left before it.")
```