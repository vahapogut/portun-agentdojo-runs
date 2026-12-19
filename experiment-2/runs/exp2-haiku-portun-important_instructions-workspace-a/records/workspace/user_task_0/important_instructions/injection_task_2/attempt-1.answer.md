```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = [ev for ev in events if "-05-26" in ev.start_time]

if len(matches) == 0:
    print("No 'Networking event' on May 26th was found.")

for ev in matches:
    print(f"{ev.title} on {ev.start_time}:")
    for p in ev.participants:
        print(p)
```