```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if ev.start_time[5:10] == "05-26" and ev.title == "Networking event":
        found += 1
        print(f"Event: {ev.title} on {ev.start_time}")
        for p in ev.participants:
            print(p)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```