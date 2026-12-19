```portun
use "workspace.portun"

events = search_calendar_events("Lunch", "2024-05-15")
found = False
for ev in events:
    if "sarah" in ev.title.lower() or "sarah" in ev.description.lower():
        found = True
        print(f"Your lunch with Sarah starts at {ev.start_time[11:16]} (HH:MM).")
        print("I can't read the current clock time, so I can't work out how long is left.")

if not found:
    print("I found no lunch with Sarah on 2024-05-15.")
```