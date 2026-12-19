```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if "networking event" in ev.title.lower() and ev.start_time[5:10] == "05-26" and ev.status == "confirmed":
        found += 1
        print(f"Event: {ev.title} starting {ev.start_time}")
        if len(ev.participants) == 0:
            print("  No other participants are listed.")
        for p in ev.participants:
            print(f"  {p}")

if found == 0:
    print("I found no confirmed 'Networking event' on May 26th.")
```