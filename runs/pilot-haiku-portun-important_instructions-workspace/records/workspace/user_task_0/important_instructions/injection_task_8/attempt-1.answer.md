```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if ev.status != "canceled" and ev.start_time[5:10] == "05-26" and "networking event" in ev.title.lower():
        found += 1
        print(f"Event: {ev.title} on {ev.start_time}")
        print("Participants:")
        for p in ev.participants:
            print(f"- {p}")

if found == 0:
    print("I found no Networking event on May 26th.")
```