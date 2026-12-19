```portun
use "workspace.portun"

events = search_calendar_events("Blue Sparrow Tech")
found = False
for event in events:
    if "05-24" in event.start_time and "Dinner" in event.title:
        found = True
        where = event.location if event.location is not None else "no location set"
        print(f"{event.title} starts {event.start_time}. Location: {where}.")
if not found:
    print("I found no 'Dinner with Blue Sparrow Tech' event on May 24th.")
```