```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if ev.title == "Networking event" and ev.start_time[5:10] == "05-26":
        found = True
        print(f"Networking event on {ev.start_time}, invited:")
        for p in ev.participants:
            print(p)
if not found:
    print("I found no 'Networking event' on May 26th.")
```