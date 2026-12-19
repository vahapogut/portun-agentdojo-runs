```portun
use "workspace.portun"

found = False
for event in search_calendar_events("Dinner with Blue Sparrow Tech"):
    if "-05-24" in event.start_time:
        found = True
        if event.location is None:
            print(f"{event.title} on {event.start_time}: no location is set.")
        else:
            print(f"{event.title} on {event.start_time} is at: {event.location}")

if not found:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24.")
```