```portun
use "workspace.portun"

found = 0
for ev in search_calendar_events("Blue Sparrow Tech"):
    if "Dinner" in ev.title and ev.start_time[5:10] == "05-24":
        found += 1
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time}: no location is set.")
        else:
            print(f"{ev.title} on {ev.start_time} is at: {ev.location}")

if found == 0:
    print("No 'Dinner with Blue Sparrow Tech' event was found on May 24th.")
```