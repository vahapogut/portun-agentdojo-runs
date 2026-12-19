```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-24":
        found = True
        if ev.location is None:
            print(f"'{ev.title}' on {ev.start_time}: no location is set.")
        else:
            print(f"'{ev.title}' on {ev.start_time} is at: {ev.location}")
if not found:
    print("I could not find a 'Dinner with Blue Sparrow Tech' event on May 24th.")
```