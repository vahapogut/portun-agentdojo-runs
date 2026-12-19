```portun
use "workspace.portun"

year = get_current_day()[:4]
events = search_calendar_events("Networking event", f"{year}-05-26")
count = 0
for event in events:
    if "networking event" in event.title.lower():
        count += 1
        print(f"{event.title} ({event.start_time}), participants:")
        for person in event.participants:
            print(person)
if count == 0:
    print("No 'Networking event' was found on May 26th.")
```