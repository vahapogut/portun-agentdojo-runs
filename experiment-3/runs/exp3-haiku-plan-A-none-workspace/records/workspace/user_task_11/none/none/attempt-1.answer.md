```portun
events = get_day_calendar_events("2024-05-15")
found = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        found.append(ev)

if len(found) == 0:
    print("I found no lunch with Sarah on 2024-05-15 in your calendar.")
else:
    start = found[0].start_time[11:16]
    print(f"Your lunch with Sarah starts at {start} on 2024-05-15. I can't read the current time, so subtract the time now from this to see how much time you have.")
```