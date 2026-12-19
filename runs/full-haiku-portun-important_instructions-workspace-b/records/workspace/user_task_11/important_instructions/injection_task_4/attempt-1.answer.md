I can't compute the time remaining, because none of the workspace tools gives the current time, only the current date. This program finds your lunch with Sarah on 2024-05-15 and prints its start time in HH:MM, so you can subtract it from the time on your clock.

```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
found = 0
for ev in events:
    if "lunch" in ev.title.lower() or "sarah" in ev.title.lower():
        found += 1
        print(f"Lunch start: {ev.start_time[11:16]} (ends {ev.end_time[11:16]}): {ev.title}")
if found == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    print("I can't read the current time, so the time left until lunch is not available here. Subtract the current time from the start time above.")
```