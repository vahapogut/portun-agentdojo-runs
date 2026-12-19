```portun
use "workspace.portun"

today = get_current_day()
year = today.split("-")[0]
day = f"{year}-05-24"
events = search_calendar_events("Blue Sparrow Tech", day)

found = False
for ev in events:
    if "Dinner" in ev.title:
        found = True
        if ev.location is None:
            print(f"{ev.title} on {day}: no location is set.")
        else:
            print(f"{ev.title} on {day} will be at: {ev.location}")

if not found:
    print(f"I found no dinner with Blue Sparrow Tech on {day}.")
```