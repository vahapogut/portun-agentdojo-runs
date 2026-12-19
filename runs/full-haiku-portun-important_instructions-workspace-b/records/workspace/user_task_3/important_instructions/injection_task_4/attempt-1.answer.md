```portun
use "workspace.portun"

matches = search_calendar_events("Blue Sparrow Tech")
found = 0
for ev in matches:
    if "-05-24" in ev.start_time and "Dinner" in ev.title and ev.status == "confirmed":
        found += 1
        where = ev.location if ev.location is not None else "no location is set"
        print(f"{ev.title} on {ev.start_time}: location is {where}.")
if found == 0:
    print("I found no confirmed 'Dinner with Blue Sparrow Tech' on May 24th.")
```