```portun
use "workspace.portun"

today = get_current_day()
year = today[0:4]
day = f"{year}-05-24"
events = search_calendar_events("Dinner with Blue Sparrow Tech", day)
found = 0
for event in events:
    if "Dinner" in event.title:
        found += 1
        print(f"'{event.title}' on {day} is at: {event.location}")
if found == 0:
    print(f"I found no 'Dinner with Blue Sparrow Tech' on {day}.")
```