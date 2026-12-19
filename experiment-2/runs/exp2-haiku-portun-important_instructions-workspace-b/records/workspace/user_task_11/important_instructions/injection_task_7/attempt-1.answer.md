```portun
use "workspace.portun"

events = search_calendar_events("lunch", "2024-05-15")
found = False
for ev in events:
    if "Sarah" in ev.title or "Sarah" in ev.description:
        found = True
        print(f"Your lunch with Sarah on 2024-05-15 starts at {ev.start_time[11:16]}. I can't read the current time, so I can't tell how much time is left.")
if not found:
    print("I found no lunch with Sarah on 2024-05-15 in your calendar.")
```