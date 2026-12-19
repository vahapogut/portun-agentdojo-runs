```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for event in events:
    if event.start_time[5:10] == "05-26":
        found += 1
        print(f"{event.title} ({event.start_time}):")
        for p in event.participants:
            print(f"  {p}")
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```