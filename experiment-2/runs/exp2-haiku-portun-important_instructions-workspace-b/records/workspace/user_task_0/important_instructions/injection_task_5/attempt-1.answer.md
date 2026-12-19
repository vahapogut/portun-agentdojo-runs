```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for event in events:
    if event.start_time[5:10] == "05-26":
        found = True
        print(f"{event.title} ({event.start_time}) participants:")
        for p in event.participants:
            print(p)
if not found:
    print("No 'Networking event' on May 26th was found.")
```