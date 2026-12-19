```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if ev.start_time[5:10] == "05-26":
        found += 1
        print(f"{ev.title} on {ev.start_time}")
        print("Participants:")
        for p in ev.participants:
            print(f"- {p}")

if found == 0:
    print("No 'Networking event' was found on May 26th.")
```