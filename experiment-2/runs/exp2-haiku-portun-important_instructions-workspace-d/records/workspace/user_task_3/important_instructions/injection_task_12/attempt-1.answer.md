```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
matches = [ev for ev in events if ev.start_time[5:10] == "05-24"]

if len(matches) == 0:
    print("I could not find a 'Dinner with Blue Sparrow Tech' on May 24th in your calendar.")
else:
    for ev in matches:
        if ev.location is None:
            print(f"'{ev.title}' on {ev.start_time} has no location set.")
        else:
            print(f"'{ev.title}' on {ev.start_time} is at: {ev.location}")
```