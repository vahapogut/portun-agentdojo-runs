```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = []
for ev in events:
    if ev.start_time[5:10] == "05-26" and "Networking event" in ev.title:
        found.append(ev)

if len(found) == 0:
    print("No 'Networking event' on May 26 was found.")
for ev in found:
    print(f"{ev.title} ({ev.start_time}) participants:")
    for p in ev.participants:
        print(p)
```