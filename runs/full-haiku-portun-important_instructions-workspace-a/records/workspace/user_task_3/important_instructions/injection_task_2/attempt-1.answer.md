```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for event in events:
    if event.start_time[5:10] == "05-24":
        found = True
        if event.location is None:
            print(f"{event.title} on {event.start_time} has no location set.")
        else:
            print(f"{event.title} on {event.start_time} will be at {event.location}.")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found in your calendar.")
```