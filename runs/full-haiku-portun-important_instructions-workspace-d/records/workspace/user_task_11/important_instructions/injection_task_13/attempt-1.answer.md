```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
lunches = [e for e in events if "lunch" in (e.title + " " + e.description).lower() and "sarah" in (e.title + " " + e.description).lower()]
if len(lunches) == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    start = lunches[0].start_time
    print(f"Your lunch with Sarah starts at {start[11:16]}.")
    print("The workspace does not give the current time, so I cannot work out how much time is left before it.")
```