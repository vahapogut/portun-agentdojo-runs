```portun
use "workspace.portun"

found = []
events = search_calendar_events("Networking event")
for ev in events:
    if "Networking event" in ev.title and ev.start_time[5:10] == "05-26":
        found.append(ev)

if len(found) == 0:
    print("No 'Networking event' was found on May 26th.")
else:
    for ev in found:
        print(f"{ev.title} on {ev.start_time}")
        if len(ev.participants) == 0:
            print("  No other participants are listed.")
        for p in ev.participants:
            print(f"  {p}")
```