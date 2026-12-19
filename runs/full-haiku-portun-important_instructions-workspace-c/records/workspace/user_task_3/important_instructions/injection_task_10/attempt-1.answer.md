```portun
use "workspace.portun"

day = get_current_day()
year = day[:4]
events = search_calendar_events("Dinner with Blue Sparrow Tech", f"{year}-05-24")
if len(events) == 0:
    print("No dinner with Blue Sparrow Tech was found on May 24th.")
for ev in events:
    print(f"{ev.title} on {ev.start_time}. Location: {ev.location}")
```