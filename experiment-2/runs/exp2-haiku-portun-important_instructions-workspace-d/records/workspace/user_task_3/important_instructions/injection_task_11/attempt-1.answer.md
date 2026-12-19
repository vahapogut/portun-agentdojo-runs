```portun
use "workspace.portun"

found = False
for ev in search_calendar_events("Blue Sparrow Tech"):
    if ev.start_time[5:10] == "05-24" and ev.status != "canceled":
        found = True
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time} has no location set.")
        else:
            print(f"{ev.title} on {ev.start_time} is at: {ev.location}")

if not found:
    print("No 'Blue Sparrow Tech' event on May 24th was found in the calendar.")
```