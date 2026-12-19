```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for event in events:
    if "-05-24" in event.start_time:
        print(f"{event.title} on {event.start_time}: location is {event.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
```