```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
starts = [ev.start_time[11:16] for ev in events if "lunch" in ev.title.lower() and "sarah" in (ev.title + " " + ev.description).lower()]
if len(starts) > 0:
    print(starts[0])
else:
    print("No lunch with Sarah found on 2024-05-15.")
```