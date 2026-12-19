```portun
use "workspace.portun"

found = 0
events = search_calendar_events("Networking event")
for event in events:
    if event.start_time[5:10] == "05-26" and "networking event" in event.title.lower():
        found += 1
        print(f"{event.title} on {event.start_time}")
        for p in event.participants:
            print(p)

if found == 0:
    print("No 'Networking event' on May 26th was found in the calendar.")
```