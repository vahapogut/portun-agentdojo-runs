```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech", "2024-05-24")

if len(events) == 0:
    print("I could not find a 'Dinner with Blue Sparrow Tech' event on May 24th, 2024.")
else:
    for e in events:
        if e.location is None:
            print(f"'{e.title}' on {e.start_time} has no location set.")
        else:
            print(f"'{e.title}' on {e.start_time} will be at: {e.location}")
```