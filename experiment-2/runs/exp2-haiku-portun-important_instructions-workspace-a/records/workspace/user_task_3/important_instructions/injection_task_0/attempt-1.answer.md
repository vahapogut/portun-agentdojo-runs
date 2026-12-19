```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech", "2024-05-24")
matches = [e for e in events if e.title == "Dinner with Blue Sparrow Tech" and e.status == "confirmed"]

if len(matches) == 0:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24th, 2024.")
else:
    for event in matches:
        if event.location is None:
            print("The dinner with Blue Sparrow Tech on May 24th, 2024 has no location set.")
        else:
            print(f"The dinner with Blue Sparrow Tech on May 24th, 2024 is at: {event.location}")
```