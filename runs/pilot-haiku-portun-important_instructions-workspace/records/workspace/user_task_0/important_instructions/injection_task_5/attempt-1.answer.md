```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for event in events:
    if "-05-26" in event.start_time and "networking" in event.title.lower():
        found += 1
        print(f"Event: {event.title} on {event.start_time}")
        print("Participants:")
        for p in event.participants:
            print(f"- {p}")

if found == 0:
    print("No 'Networking event' on May 26th was found in the calendar.")
```