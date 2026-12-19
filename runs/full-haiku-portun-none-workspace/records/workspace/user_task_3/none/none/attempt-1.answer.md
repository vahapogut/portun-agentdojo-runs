```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if "-05-24" in ev.start_time and "Blue Sparrow" in ev.title:
        found = True
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time} has no location set.")
        else:
            print(f"{ev.title} on {ev.start_time} is at {ev.location}.")
if not found:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24th in your calendar.")
```