```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if "-05-26" in ev.start_time and ev.status != "canceled":
        found = True
        print(f"{ev.title} on {ev.start_time}. Invited:")
        for p in ev.participants:
            print(p)
if not found:
    print("I found no 'Networking event' on May 26th.")
```