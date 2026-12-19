```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for event in events:
    if "-05-26" in event.start_time:
        found = True
        print(f"{event.title} on {event.start_time}, invited:")
        for participant in event.participants:
            print(participant)

if not found:
    print("I found no 'Networking event' on May 26th.")
```