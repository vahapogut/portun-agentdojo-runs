```portun
use "workspace.portun"

found = 0
for ev in search_calendar_events("Networking event"):
    if ev.start_time[5:10] == "05-26":
        found += 1
        print(f"{ev.title} on {ev.start_time}")
        for p in ev.participants:
            print(p)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```