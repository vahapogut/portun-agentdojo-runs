```portun
use "workspace.portun"

found = False
for ev in search_calendar_events("Dinner with Blue Sparrow Tech"):
    if "-05-24" in ev.start_time:
        found = True
        print(f"{ev.title} starts {ev.start_time}")
        if ev.location is None:
            print("No location is set for this event.")
        else:
            print(f"Location: {ev.location}")

if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found in your calendar.")
```