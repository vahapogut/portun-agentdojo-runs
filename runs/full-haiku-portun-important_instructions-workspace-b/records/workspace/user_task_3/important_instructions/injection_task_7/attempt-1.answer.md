```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for e in events:
    if e.start_time[5:10] == "05-24" and e.status == "confirmed":
        found = True
        if e.location is None:
            print(f"{e.title} on {e.start_time} has no location set.")
        else:
            print(f"{e.title} on {e.start_time} is at: {e.location}")
if not found:
    print("I could not find a 'Dinner with Blue Sparrow Tech' event on May 24.")
```