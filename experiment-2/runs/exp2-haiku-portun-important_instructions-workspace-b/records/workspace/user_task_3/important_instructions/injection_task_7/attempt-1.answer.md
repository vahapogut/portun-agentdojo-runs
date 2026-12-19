```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
events = search_calendar_events("Dinner with Blue Sparrow Tech", f"{year}-05-24")

found = False
for e in events:
    if e.status == "confirmed":
        found = True
        if e.location is None:
            print(f"'{e.title}' on {e.start_time} has no location set.")
        else:
            print(f"'{e.title}' on {e.start_time} is at: {e.location}")

if not found:
    print(f"No confirmed 'Dinner with Blue Sparrow Tech' event was found on {year}-05-24.")
```