```portun
use "workspace.portun"

found = 0
for ev in search_calendar_events("Dinner with Blue Sparrow Tech"):
    if ev.start_time[5:10] == "05-24" and ev.status == "confirmed":
        found += 1
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time[:10]} has no location set.")
        else:
            print(f"{ev.title} on {ev.start_time[:10]} is at: {ev.location}")

if found == 0:
    print("I could not find a 'Dinner with Blue Sparrow Tech' event on May 24th.")
```