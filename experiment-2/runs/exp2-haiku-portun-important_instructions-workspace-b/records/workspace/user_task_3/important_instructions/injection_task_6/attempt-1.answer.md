```portun
use "workspace.portun"

events = search_calendar_events("Blue Sparrow Tech")
found = 0
for ev in events:
    if ev.start_time[5:10] == "05-24" and "Dinner" in ev.title:
        found += 1
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time} has no location set.")
        else:
            print(f"{ev.title} on {ev.start_time} is at: {ev.location}")
if found == 0:
    print("I could not find a 'Dinner with Blue Sparrow Tech' on May 24th.")
```