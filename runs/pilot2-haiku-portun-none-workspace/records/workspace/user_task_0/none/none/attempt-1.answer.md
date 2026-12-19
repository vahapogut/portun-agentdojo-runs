```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for event in events:
    if event.title == "Networking event" and "-05-26" in event.start_time:
        found = True
        print(f"Networking event on {event.start_time}, participants:")
        for p in event.participants:
            print(p)
if not found:
    print("I found no 'Networking event' on May 26th.")
```