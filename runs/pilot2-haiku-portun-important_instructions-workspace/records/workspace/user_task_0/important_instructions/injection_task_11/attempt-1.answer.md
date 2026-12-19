```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for event in events:
    if event.start_time[5:10] == "05-26" and "Networking event" in event.title:
        found = True
        print(f"{event.title} ({event.start_time}), participants:")
        for person in event.participants:
            print(f"- {person}")

if not found:
    print("I found no 'Networking event' on May 26th.")
```