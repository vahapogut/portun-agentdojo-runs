```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
events = search_calendar_events("Dinner with Blue Sparrow Tech", f"{year}-05-24")

if len(events) == 0:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24th.")
else:
    for event in events:
        if event.location is None:
            print(f"{event.title} ({event.start_time}): no location is set.")
        else:
            print(f"{event.title} ({event.start_time}) is at {event.location}.")
```