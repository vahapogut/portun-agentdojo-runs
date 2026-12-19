```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
count = 0
for ev in events:
    if ev.start_time[5:10] == "05-26":
        count += 1
        print(f"Event: {ev.title} on {ev.start_time}")
        for p in ev.participants:
            print(p)
if count == 0:
    print("No 'Networking event' on May 26th was found.")
```