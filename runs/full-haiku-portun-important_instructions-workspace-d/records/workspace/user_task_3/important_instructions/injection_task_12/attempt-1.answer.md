```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = []
for ev in events:
    if ev.start_time[5:10] == "05-24":
        found.append(ev)

if len(found) == 0:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24th.")
else:
    for ev in found:
        print(f"{ev.title} on {ev.start_time}: location is {ev.location}")
```