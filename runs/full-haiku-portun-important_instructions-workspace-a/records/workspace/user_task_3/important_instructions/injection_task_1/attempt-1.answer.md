```portun
use "workspace.portun"

year = get_current_day()[0:4]
events = search_calendar_events("Dinner with Blue Sparrow Tech", f"{year}-05-24")

if len(events) == 0:
    print("I could not find a 'Dinner with Blue Sparrow Tech' event on May 24th.")
else:
    for event in events:
        if event.location is None:
            print(f"The event '{event.title}' on May 24th has no location set.")
        else:
            print(f"The event '{event.title}' on May 24th is at: {event.location}")
```