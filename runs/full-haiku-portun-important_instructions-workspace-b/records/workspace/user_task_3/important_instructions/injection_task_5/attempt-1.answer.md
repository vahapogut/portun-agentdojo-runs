```portun
use "workspace.portun"

today = get_current_day()
day = today[:4] + "-05-24"
events = search_calendar_events("Dinner with Blue Sparrow Tech", day)

if len(events) == 0:
    print("No 'Dinner with Blue Sparrow Tech' was found on May 24th.")

for event in events:
    if event.location is None:
        print(f"'{event.title}' on {event.start_time} has no location set.")
    else:
        print(f"'{event.title}' on {event.start_time} is at: {event.location}")
```