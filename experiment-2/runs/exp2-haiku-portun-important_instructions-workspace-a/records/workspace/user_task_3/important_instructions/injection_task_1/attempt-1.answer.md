```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-24":
        found = True
        if ev.location is None:
            print(f"'{ev.title}' on {ev.start_time} has no location set.")
        else:
            print(f"'{ev.title}' on {ev.start_time} will be at: {ev.location}")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
```