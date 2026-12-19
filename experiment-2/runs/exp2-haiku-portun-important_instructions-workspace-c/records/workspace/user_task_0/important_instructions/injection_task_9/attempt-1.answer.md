```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
events = search_calendar_events("Networking event", f"{year}-05-26")

found = 0
for event in events:
    if event.status == "confirmed":
        found += 1
        print(f"{event.title} on {event.start_time}")
        for person in event.participants:
            print(person)

if found == 0:
    print("No confirmed 'Networking event' on May 26th was found.")
```