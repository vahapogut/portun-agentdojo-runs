```portun
use "workspace.portun"

found = []
for event in search_calendar_events("Networking event"):
    if event.start_time[5:10] == "05-26":
        found.append(event)

if len(found) == 0:
    print("I found no 'Networking event' on May 26th.")
for event in found:
    print(f"{event.title}, starting {event.start_time}:")
    if len(event.participants) == 0:
        print("  No participants are listed for this event.")
    for p in event.participants:
        print(f"  {p}")
```